
import argparse
import json
import os
from pathlib import Path

REGION = "us-east-1"
PIPELINE_NAME = "BasicMLOpsPipeline"
MODEL_GROUP = "BasicMLOpsModelGroup"
# Account ID and bucket are configuration, never supply AWS keys here.
LABS = {
    "thanh": ("339712951007", "basic-mlops-339712951007"),
    "phuc": ("177641718542", "basic-mlops"),
}

LOCAL = "/opt/ml/processing"

SKLEARN_IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-scikit-learn:1.2-1-cpu-py3"
)

XGBOOST_IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-xgboost:1.7-1"
)

def get(path):
    return {"Get": path}

def join(*values):
    return {
        "Std:Join": {
            "On": "/",
            "Values": list(values)
        }
    }

execution_id = get("Execution.PipelineExecutionId")

def processing_input(name, uri, local_folder):
    return {
        "InputName": name,
        "S3Input": {
            "S3Uri": uri,
            "LocalPath": f"{LOCAL}/input/{local_folder}",
            "S3DataType": "S3Prefix",
            "S3InputMode": "File"
        }
    }

def processing_output(name, uri):
    return {
        "OutputName": name,
        "S3Output": {
            "S3Uri": uri,
            "LocalPath": f"{LOCAL}/output/{name}",
            "S3UploadMode": "EndOfJob"
        }
    }

def processing_resources():
    return {
        "ClusterConfig": {
            "InstanceCount": 1,
            "InstanceType": "ml.m5.large",
            "VolumeSizeInGB": 10
        }
    }

def processed(name):
    return get(
        f"Steps.Processing.ProcessingOutputConfig."
        f"Outputs['{name}'].S3Output.S3Uri"
    )

def training_channel(name):
    return {
        "ChannelName": name,
        "ContentType": "text/csv",
        "DataSource": {
            "S3DataSource": {
                "S3DataType": "S3Prefix",
                "S3Uri": processed(name),
                "S3DataDistributionType": "FullyReplicated"
            }
        }
    }

def build_definition(bucket, role):
    BASE = f"s3://{bucket}"
    ROLE = role
    # STEP 1: PROCESSING

    step_processing = {
        "Name": "Processing",
        "Type": "Processing",
        "Arguments": {
            "RoleArn": ROLE,
            "AppSpecification": {
                "ImageUri": SKLEARN_IMAGE,
                "ContainerEntrypoint": [
                    "python3",
                    f"{LOCAL}/input/code/preprocess.py"
                ]
            },
            "ProcessingResources": processing_resources(),
            "ProcessingInputs": [
                processing_input(
                    "code",
                    f"{BASE}/scripts/week3/preprocess.py",
                    "code"
                ),
                processing_input(
                    "raw",
                    get("Parameters.InputData"),
                    "raw"
                ),
                processing_input(
                    "test-input",
                    f"{BASE}/evaluation/test.csv",
                    "test"
                )
            ],
            "ProcessingOutputConfig": {
                "Outputs": [
                    processing_output(
                        name,
                        join(
                            BASE,
                            "processed-data/pipeline",
                            execution_id,
                            name
                        )
                    )
                    for name in [
                        "train", "validation", "test", "encoder"
                    ]
                ]
            },
            "StoppingCondition": {
                "MaxRuntimeInSeconds": 1800
            }
        }
    }

    # STEP 2: TRAINING

    step_training = {
        "Name": "Training",
        "Type": "Training",
        "Arguments": {
            "RoleArn": ROLE,
            "AlgorithmSpecification": {
                "TrainingImage": XGBOOST_IMAGE,
                "TrainingInputMode": "File"
            },
            "HyperParameters": {
                "objective": "reg:squarederror",
                "eval_metric": "rmse",
                "num_round": "60",
                "max_depth": "2",
                "eta": "0.15",
                "subsample": "0.8",
                "colsample_bytree": "0.8",
                "min_child_weight": "10",
                "early_stopping_rounds": "10",
                "seed": "42"
            },
            "InputDataConfig": [
                training_channel("train"),
                training_channel("validation")
            ],
            "OutputDataConfig": {
                "S3OutputPath": join(
                    BASE,
                    "model-artifacts/pipeline",
                    execution_id
                )
            },
            "ResourceConfig": {
                "InstanceType": "ml.m5.large",
                "InstanceCount": 1,
                "VolumeSizeInGB": 10
            },
            "StoppingCondition": {
                "MaxRuntimeInSeconds": 1800
            }
        }
    }

    model_uri = get(
        "Steps.Training.ModelArtifacts.S3ModelArtifacts"
    )

    evaluation_uri = join(
        BASE,
        "evaluation/pipeline",
        execution_id
    )

    # STEP 3: EVALUATION

    step_evaluation = {
        "Name": "Evaluation",
        "Type": "Processing",
        "Arguments": {
            "RoleArn": ROLE,
            "AppSpecification": {
                "ImageUri": XGBOOST_IMAGE,
                "ContainerEntrypoint": [
                    "python3",
                    f"{LOCAL}/input/code/evaluate.py"
                ]
            },
            "ProcessingResources": processing_resources(),
            "ProcessingInputs": [
                processing_input(
                    "code",
                    f"{BASE}/scripts/evaluate.py",
                    "code"
                ),
                processing_input(
                    "model",
                    model_uri,
                    "model"
                ),
                processing_input(
                    "test-input",
                    processed("test"),
                    "test"
                ),
                processing_input(
                    "train-input",
                    processed("train"),
                    "train"
                )
            ],
            "ProcessingOutputConfig": {
                "Outputs": [
                    processing_output(
                        "evaluation",
                        evaluation_uri
                    )
                ]
            },
            "StoppingCondition": {
                "MaxRuntimeInSeconds": 1800
            }
        },
        "PropertyFiles": [
            {
                "PropertyFileName": "EvaluationReport",
                "OutputName": "evaluation",
                "FilePath": "evaluation.json"
            }
        ]
    }

    # STEP 5: REGISTER MODEL

    step_register = {
        "Name": "RegisterModel",
        "Type": "RegisterModel",
        "Arguments": {
            "ModelPackageGroupName": MODEL_GROUP,
            "ModelApprovalStatus": "PendingManualApproval",

            "InferenceSpecification": {
                "Containers": [
                    {
                        "Image": XGBOOST_IMAGE,
                        "ModelDataUrl": model_uri
                    }
                ],
                "SupportedContentTypes": ["text/csv"],
                "SupportedResponseMIMETypes": ["text/csv"],
                "SupportedRealtimeInferenceInstanceTypes": [
                    "ml.m5.large"
                ],
                "SupportedTransformInstanceTypes": [
                    "ml.m5.large"
                ]
            },

            "ModelMetrics": {
                "ModelQuality": {
                    "Statistics": {
                        "ContentType": "application/json",
                        "S3Uri": join(
                            evaluation_uri,
                            "evaluation.json"
                        )
                    }
                }
            }
        }
    }

    # STEP 4: CONDITION

    step_condition = {
        "Name": "Condition",
        "Type": "Condition",
        "Arguments": {
            "Conditions": [
                {
                    "Type": "LessThanOrEqualTo",
                    "LeftValue": {
                        "Std:JsonGet": {
                            "PropertyFile": get(
                                "Steps.Evaluation."
                                "PropertyFiles.EvaluationReport"
                            ),
                            "Path": "regression_metrics.rmse.value"
                        }
                    },
                    "RightValue": get(
                        "Parameters.RMSEThreshold"
                    )
                }
            ],
            "IfSteps": [step_register],
            "ElseSteps": []
        }
    }

    definition = {
        "Version": "2020-12-01",
        "Metadata": {},

        "Parameters": [
            {
                "Name": "InputData",
                "Type": "String",
                "DefaultValue": (
                    f"{BASE}/raw-data/"
                )
            },
            {
                "Name": "RMSEThreshold",
                "Type": "Float",
                "DefaultValue": 25.0
            }
        ],

        "Steps": [
            step_processing,
            step_training,
            step_evaluation,
            step_condition
        ]
    }

    return definition


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab", choices=LABS, default=os.getenv("MLOPS_LAB"),
                        help="Select thanh or phuc. Alternatively set MLOPS_LAB.")
    parser.add_argument("--apply", action="store_true",
                        help="Update an existing pipeline without starting a run")
    parser.add_argument("--output", type=Path,
                        help="Optional destination for generated JSON")
    args = parser.parse_args()
    if args.lab not in LABS:
        parser.error("Choose --lab thanh or --lab phuc")

    account, bucket = LABS[args.lab]
    role = f"arn:aws:iam::{account}:role/LabRole"
    definition = build_definition(bucket, role)
    destination = args.output or Path(__file__).with_name("pipeline-definition.json")
    destination.write_text(json.dumps(definition, indent=4) + "\n", encoding="utf-8")
    print(f"Lab={args.lab} Account={account} Region={REGION}")
    print(f"InputData=s3://{bucket}/raw-data/")
    print(f"Definition saved to {destination}")
    if not args.apply:
        print("Offline only. No AWS changes.")
        return

    import boto3
    session = boto3.Session(region_name=REGION)
    actual = session.client("sts").get_caller_identity()["Account"]
    if actual != account:
        raise SystemExit(f"Wrong AWS account {actual} for lab {args.lab}. No update.")
    sm = session.client("sagemaker")
    current = sm.describe_pipeline(PipelineName=PIPELINE_NAME)
    if current["RoleArn"] != role or current["PipelineStatus"] != "Active":
        raise SystemExit("Check existing pipeline status and LabRole before updating.")
    s3 = session.client("s3")
    for key in ("scripts/week3/preprocess.py", "scripts/evaluate.py",
                "evaluation/test.csv", "raw-data/data_v1.csv", "raw-data/data_v2.csv"):
        meta = s3.head_object(Bucket=bucket, Key=key, ExpectedBucketOwner=account)
        if not meta["ContentLength"]:
            raise SystemExit(f"Empty S3 input: {key}")
    # Keep existing tags. UpdatePipeline does not accept Tags.
    result = sm.update_pipeline(
        PipelineName=PIPELINE_NAME,
        PipelineDefinition=json.dumps(definition),
        RoleArn=role,
        ParallelismConfiguration={"MaxParallelExecutionSteps": 1},
    )
    print("Updated:", result["PipelineArn"])
    print("No execution started by this script.")


if __name__ == "__main__":
    main()
