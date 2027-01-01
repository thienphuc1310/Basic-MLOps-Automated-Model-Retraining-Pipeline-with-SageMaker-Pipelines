import os
from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

BASE = os.environ.get("PROCESSING_BASE", "/opt/ml/processing")
TARGET = "Purchase Amount (USD)"

NUMERIC = ["Age", "Previous Purchases"]

CATEGORICAL = [
    "Gender",
    "Item Purchased",
    "Category",
    "Location",
    "Size",
    "Color",
    "Season",
    "Subscription Status",
    "Preferred Payment Method",
    "Frequency of Purchases",
    "Product Tier"
]

FEATURES = NUMERIC + CATEGORICAL

# Load all CSV files in the S3 prefix, including nested folders.
files = sorted(Path(BASE, "input", "raw").rglob("*.csv"))
if not files:
    raise ValueError("No training CSV files found")

required = ["Customer ID"] + FEATURES + [TARGET]
test = pd.read_csv(f"{BASE}/input/test/test.csv")

def validate(df, label, expected_columns=None):
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"{label}: missing columns {sorted(missing)}")
    if expected_columns is not None and set(df.columns) != set(expected_columns):
        raise ValueError(f"{label}: CSV schema differs from training schema")
    if df.empty:
        raise ValueError(f"{label}: no records")
    if df[required].isnull().any().any():
        raise ValueError(f"{label}: missing values detected")
    for col in NUMERIC + [TARGET]:
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise ValueError(f"{label}: {col} must be numeric")
        if not np.isfinite(df[col]).all():
            raise ValueError(f"{label}: {col} has non-finite values")

frames = []
columns = None
for file in files:
    df = pd.read_csv(file)
    validate(df, str(file), columns)
    if columns is None:
        columns = list(df.columns)
    frames.append(df[columns])
    print(f"Input file: {file.name} - {len(df)} records", flush=True)

data = pd.concat(frames, ignore_index=True)
print("Input records before deduplication:", len(data), flush=True)

# Exact duplicate rows can be safely removed. Conflicting IDs must be investigated.
original_count = len(data)
data = data.drop_duplicates().reset_index(drop=True)
print("Duplicate rows removed:", original_count - len(data), flush=True)
if data["Customer ID"].duplicated().any():
    raise ValueError("Conflicting training rows share a Customer ID")

validate(test, "test.csv", columns)
if test["Customer ID"].duplicated().any():
    raise ValueError("Duplicate Customer ID in test data")

if set(data["Customer ID"]) & set(test["Customer ID"]):
    raise ValueError("Training and test data overlap")

print("Input records after deduplication:", len(data), flush=True)
print("Test records:", len(test), flush=True)

train, validation = train_test_split(
    data,
    test_size=0.2,
    random_state=42
)

encoder = ColumnTransformer([
    ("numeric", "passthrough", NUMERIC),
    ("categorical", OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    ), CATEGORICAL)
])

encoder.fit(train[FEATURES])

for name, df in [
    ("train", train),
    ("validation", validation),
    ("test", test)
]:
    x = encoder.transform(df[FEATURES])
    y = df[TARGET].to_numpy()

    result = np.column_stack([y, x])

    folder = f"{BASE}/output/{name}"
    os.makedirs(folder, exist_ok=True)

    pd.DataFrame(result).to_csv(
        f"{folder}/{name}.csv",
        index=False,
        header=False
    )

    print(f"{name}: {len(df)} records")

os.makedirs(f"{BASE}/output/encoder", exist_ok=True)

joblib.dump(
    encoder,
    f"{BASE}/output/encoder/encoder.joblib"
)

print("Processing completed successfully!")
