#!/usr/bin/env bash
# Run from the root of the group repo on Thanh's AWS CloudShell.
# AWS operations are read-only; downloads and audit log are saved locally.
set -euo pipefail
export AWS_DEFAULT_REGION=us-east-1
export AWS_PAGER=""
ACCOUNT=339712951007
BUCKET=basic-mlops-339712951007
GROUP=BasicMLOpsModelGroup
OUT=week4/thanh
if [[ "$(aws sts get-caller-identity --query Account --output text)" != "$ACCOUNT" ]]; then
  echo "Wrong account. Switch to Thanh's Learner Lab." >&2
  exit 1
fi
if [[ ! -f evaluation/test.csv || ! -f week4/verify_week4.py ]]; then
  echo "Run from repository root after adding week4/verify_week4.py." >&2
  exit 1
fi
mkdir -p "$OUT"
{
  date -u
  echo "Account: $ACCOUNT | Region: $AWS_DEFAULT_REGION"
  for version in 1 2; do
    arn="arn:aws:sagemaker:us-east-1:$ACCOUNT:model-package/$GROUP/$version"
    echo "Model package: $arn"
    aws sagemaker describe-model-package --model-package-name "$arn" \
      --query '{Version:ModelPackageVersion,Created:CreationTime,Status:ModelPackageStatus,Approval:ModelApprovalStatus,Evaluation:ModelMetrics.ModelQuality.Statistics.S3Uri}' \
      --output json | tee "$OUT/model-package-v$version.json"
    uri=$(aws sagemaker describe-model-package --model-package-name "$arn" \
      --query 'ModelMetrics.ModelQuality.Statistics.S3Uri' --output text)
    if [[ "$uri" != "s3://$BUCKET/"* ]]; then
      echo "Unexpected or absent evaluation URI: $uri" >&2
      exit 1
    fi
    aws s3 cp "$uri" "$OUT/evaluation-v$version.json" --only-show-errors
  done
  python3 week4/verify_week4.py --metrics-only \
    --v1 "$OUT/evaluation-v1.json" --v2 "$OUT/evaluation-v2.json"
} | tee "$OUT/registry-comparison.txt"
