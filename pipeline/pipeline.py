import boto3
import json

REGION = "us-east-1"
BUCKET = "basic-mlops"
ROLE = "arn:aws:iam::177641718542:role/LabRole"

PIPELINE_NAME = "BasicMLOpsPipeline"
MODEL_GROUP = "BasicMLOpsModelGroup"

BASE = f"s3://{BUCKET}"
LOCAL = "/opt/ml/processing"

SKLEARN_IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-scikit-learn:1.2-1-cpu-py3"
)

XGBOOST_IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-xgboost:1.7-1"
)

sm = boto3.client("sagemaker", region_name=REGION)

TAGS = [
    {"Key": "Project", "Value": "BasicMLOps"},
    {"Key": "Owner", "Value": "Phuc-Thanh"}
]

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
                f"{BASE}/scripts/preprocess.py",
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
                f"{BASE}/raw-data/data_v1.csv"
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

with open("pipeline/pipeline-definition.json", "w") as f:
    json.dump(definition, f, indent=4)

response = sm.create_pipeline(
    PipelineName=PIPELINE_NAME,
    PipelineDescription="Automated model retraining",
    PipelineDefinition=json.dumps(definition),
    RoleArn=ROLE,
    Tags=TAGS,
    ParallelismConfiguration={
        "MaxParallelExecutionSteps": 1
    }
)

print("Pipeline created successfully")
print("Pipeline ARN:", response["PipelineArn"])
