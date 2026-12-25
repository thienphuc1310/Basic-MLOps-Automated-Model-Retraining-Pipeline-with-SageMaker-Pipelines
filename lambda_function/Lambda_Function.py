import boto3
import os

sm = boto3.client("sagemaker")
BUCKET_NAME = os.environ["BUCKET_NAME"]


def lambda_handler(event, context):

    bucket = event["detail"]["bucket"]["name"]
    key = event["detail"]["object"]["key"]

    if bucket != BUCKET_NAME or key != "raw-data/data_v2.csv":
        return {"status": "ignored"}

    response = sm.start_pipeline_execution(
        PipelineName="BasicMLOpsPipeline",
        PipelineParameters=[
            {
                "Name": "InputData",
                "Value": f"s3://{bucket}/raw-data/"
            }
        ],
        ClientRequestToken=event["id"]
    )

    print(response["PipelineExecutionArn"])

    return {"status": "started"}