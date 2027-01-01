import os
import json
import tarfile
import numpy as np
import xgboost as xgb

BASE = os.environ.get("PROCESSING_BASE", "/opt/ml/processing")

model_path = f"{BASE}/input/model/model.tar.gz"

with tarfile.open(model_path, "r:gz") as archive:
    member = next(
        m for m in archive.getmembers()
        if m.isfile()
        and os.path.basename(m.name) == "xgboost-model"
    )

    model_data = archive.extractfile(member).read()

model = xgb.Booster()
model.load_model(bytearray(model_data))

test = np.loadtxt(
    f"{BASE}/input/test/test.csv",
    delimiter=",",
    ndmin=2
)

train = np.loadtxt(
    f"{BASE}/input/train/train.csv",
    delimiter=",",
    ndmin=2
)

y_test = test[:, 0]
x_test = test[:, 1:]

dtest = xgb.DMatrix(x_test)

best_iteration = model.attr("best_iteration")

if best_iteration is not None:
    end = min(
        int(best_iteration) + 1,
        model.num_boosted_rounds()
    )
    predictions = model.predict(
        dtest,
        iteration_range=(0, end)
    )
else:
    predictions = model.predict(dtest)

errors = y_test - predictions

mse = float(np.mean(errors ** 2))
rmse = float(np.sqrt(mse))
mae = float(np.mean(np.abs(errors)))

r2 = float(
    1 - np.sum(errors ** 2)
    / np.sum((y_test - np.mean(y_test)) ** 2)
)

baseline = float(np.mean(train[:, 0]))
baseline_rmse = float(
    np.sqrt(np.mean((y_test - baseline) ** 2))
)

report = {
    "regression_metrics": {
        "mse": {"value": mse},
        "rmse": {"value": rmse},
        "mae": {"value": mae},
        "r2": {"value": r2},
        "baseline_rmse": {"value": baseline_rmse}
    },
    "test_records": len(y_test)
}

output = f"{BASE}/output/evaluation"
os.makedirs(output, exist_ok=True)

with open(f"{output}/evaluation.json", "w") as f:
    json.dump(report, f, indent=4)

print(json.dumps(report, indent=4))
print("Evaluation completed successfully!")
