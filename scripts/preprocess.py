import os
import glob
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

BASE = "/opt/ml/processing"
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
    "Frequency of Purchases"
]

FEATURES = NUMERIC + CATEGORICAL

files = glob.glob(f"{BASE}/input/raw/*.csv")
if len(files) != 1:
    raise ValueError("Expected exactly one training CSV")

data = pd.read_csv(files[0])
test = pd.read_csv(f"{BASE}/input/test/test.csv")

print("Input records:", len(data))
print("Test records:", len(test))

if set(data["Customer ID"]) & set(test["Customer ID"]):
    raise ValueError("Training and test data overlap")

for df in [data, test]:
    if df[FEATURES + [TARGET]].isnull().any().any():
        raise ValueError("Missing values detected")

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
