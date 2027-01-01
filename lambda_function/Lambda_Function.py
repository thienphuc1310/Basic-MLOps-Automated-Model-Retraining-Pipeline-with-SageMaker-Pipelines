import boto3
import os

sm = boto3.client("sagemaker")
BUCKET_NAME = os.environ["BUCKET_NAME"]


def lambda_handler(event, context):

    bucket = event["detail"]["bucket"]["name"]
    key = event["detail"]["object"]["key"]

    if bucket != BUCKET_NAME or not key.endswith(".csv"):
        return {"status": "ignored"}

    if key.startswith("raw-data/advanced/"):
        pipeline_name = "AdvancedMLOpsPipeline"
        input_prefix = "raw-data/advanced/"
    elif key.startswith("raw-data/"):
        pipeline_name = "BasicMLOpsPipeline"
        input_prefix = "raw-data/"
    else:
        return {"status": "ignored"}

    response = sm.start_pipeline_execution(
        PipelineName=pipeline_name,
        PipelineParameters=[
            {
                "Name": "InputData",
                "Value": f"s3://{bucket}/{input_prefix}"
            }
        ],
        ClientRequestToken=event["id"]
    )

    print(response["PipelineExecutionArn"])

    return {"status": "started"}
