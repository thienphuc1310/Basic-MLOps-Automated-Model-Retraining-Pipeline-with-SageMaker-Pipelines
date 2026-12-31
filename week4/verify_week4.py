"""Read-only local audit of Basic MLOps. Run from repository root.
Optional --v1/--v2 accept actual evaluation JSON downloaded from Model Registry.
No AWS API calls, deployments or training jobs.
"""
import argparse
import contextlib
import csv
import json
import math
import os
from pathlib import Path
import runpy
import shutil
import statistics
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

def check(condition, name):
    if not condition:
        raise AssertionError(name)
    print("PASS:", name)

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)

def audit(root):
    a, b, t = [read_csv(root / p) for p in (
        "raw-data/data_v1.csv", "raw-data/data_v2.csv", "evaluation/test.csv")]
    check(a[0] == b[0] == t[0], "CSV schema consistent")
    rows = a[1] + b[1]
    ids = [row["Customer ID"] for row in rows]
    test_ids = [row["Customer ID"] for row in t[1]]
    unique = len({tuple(row[k] for k in a[0]) for row in rows})
    print(f"v1={len(a[1])} v2={len(b[1])} combined={len(rows)} unique={unique} test={len(test_ids)}")
    print(f"Data growth: {(len(rows)/len(a[1])-1)*100:.4f}%")
    check(len(ids) == len(set(ids)) == unique, "no duplicate/conflicting training records")
    check(len(test_ids) == len(set(test_ids)) and not set(ids)&set(test_ids), "test IDs independent")
    return a,b,t

def test_preprocess(root, a, b, t):
    for scenario in ["v1", "combined", "duplicate", "conflicting ID", "test overlap"]:
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            raw = base/"input/raw"; raw.mkdir(parents=True)
            test = base/"input/test"; test.mkdir()
            shutil.copyfile(root/"evaluation/test.csv", test/"test.csv")
            shutil.copyfile(root/"raw-data/data_v1.csv", raw/"data_v1.csv")
            if scenario != "v1":
                shutil.copyfile(root/"raw-data/data_v2.csv", raw/"data_v2.csv")
            if scenario in ("duplicate", "conflicting ID", "test overlap"):
                row = dict(t[1][0] if scenario=="test overlap" else a[1][0])
                if scenario=="conflicting ID":
                    row["Purchase Amount (USD)"] = str(float(row["Purchase Amount (USD)"])+1)
                with (raw/"extra.csv").open("w", newline="", encoding="utf-8") as f:
                    w=csv.DictWriter(f,fieldnames=a[0]); w.writeheader(); w.writerow(row)
            env = dict(os.environ, PROCESSING_BASE=str(base))
            p = subprocess.run([sys.executable,str(root/"scripts/preprocess.py")],
                               env=env,capture_output=True,text=True)
            if scenario in ("conflicting ID","test overlap"):
                expected = "Conflicting training rows" if scenario=="conflicting ID" else "Training and test data overlap"
                check(p.returncode!=0 and expected in p.stderr, f"preprocess rejects {scenario}")
            else:
                if p.returncode: raise RuntimeError(p.stderr)
                n = len(a[1]) if scenario=="v1" else len(a[1])+len(b[1])
                counts = [sum(1 for _ in (base/f"output/{name}/{name}.csv").open()) for name in ("train","validation","test")]
                check(counts==[n-math.ceil(n*.2),math.ceil(n*.2),len(t[1])],f"preprocess {scenario}: train/validation/test={counts}")
                if scenario=="duplicate":
                    check("Duplicate rows removed: 1" in p.stdout,"exact duplicate removed")

def test_pipeline(root):
    p = runpy.run_path(str(root/"pipeline/pipeline.py"))
    for lab, (account,bucket) in p["LABS"].items():
        d=p["build_definition"](bucket,f"arn:aws:iam::{account}:role/LabRole")
        params={x["Name"]:x["DefaultValue"] for x in d["Parameters"]}
        check(params["InputData"]==f"s3://{bucket}/raw-data/" and params["RMSEThreshold"]==25, f"{lab}: S3 directory and quality threshold")
        steps=d["Steps"]
        check([x["Name"] for x in steps]==["Processing","Training","Evaluation","Condition"] and [x["Name"] for x in steps[-1]["Arguments"]["IfSteps"]]==["RegisterModel"],f"{lab}: five steps including conditional RegisterModel")
        raw=next(x for x in steps[0]["Arguments"]["ProcessingInputs"] if x["InputName"]=="raw")
        check(raw["S3Input"]["S3Uri"]=={"Get":"Parameters.InputData"} and raw["S3Input"]["S3DataType"]=="S3Prefix",f"{lab}: processing consumes prefix")
        condition=steps[-1]["Arguments"]["Conditions"][0]
        check(condition["Type"]=="LessThanOrEqualTo" and condition["LeftValue"]["Std:JsonGet"]["Path"]=="regression_metrics.rmse.value" and condition["RightValue"]=={"Get":"Parameters.RMSEThreshold"},f"{lab}: correct RMSE condition")

def test_lambda(root):
    calls=[]
    def start(**kwargs):
        calls.append(kwargs)
        return {"PipelineExecutionArn":"mock-execution-arn"}
    fake=SimpleNamespace(client=lambda service: SimpleNamespace(start_pipeline_execution=start))
    with patch.dict(sys.modules,{"boto3":fake}),patch.dict(os.environ,{"BUCKET_NAME":"basic-mlops"}):
        fn=runpy.run_path(str(root/"lambda_function/Lambda_Function.py"))["lambda_handler"]
        def event(bucket,key):
            return {"id":"12345678-1234-1234-1234-123456789abc","detail":{"bucket":{"name":bucket},"object":{"key":key}}}
        check(fn(event("other","raw-data/data_v2.csv"),None)["status"]=="ignored" and not calls,"Lambda ignores wrong bucket")
        check(fn(event("basic-mlops","processed-data/output.csv"),None)["status"]=="ignored" and not calls,"Lambda ignores wrong key")
        valid=event("basic-mlops","raw-data/data_v2.csv")
        check(fn(valid,None)["status"]=="started" and len(calls)==1,"Lambda starts pipeline (mock)")
        check(calls[0]=={"PipelineName":"BasicMLOpsPipeline","PipelineParameters":[{"Name":"InputData","Value":"s3://basic-mlops/raw-data/"}],"ClientRequestToken":valid["id"]},"Lambda passes cumulative prefix and event token")

def compare(v1,v2,test_rows):
    y=[float(row["Purchase Amount (USD)"]) for row in test_rows]
    var=statistics.pvariance(y)
    def load(p):
        d=json.loads(p.read_text())
        m={k:float(v["value"]) for k,v in d["regression_metrics"].items()}
        check(d["test_records"]==len(y), f"{p.name}: correct test count")
        check(math.isclose(m["rmse"]**2,m["mse"],rel_tol=1e-7),f"{p.name}: RMSE squared equals MSE")
        check(math.isclose(1-m["mse"]/var,m["r2"],abs_tol=1e-7),f"{p.name}: R2 consistent with CSV test target variance")
        return m
    old,new=load(v1),load(v2)
    print(f"{'Metric':<18}{'Version 1':>14}{'Version 2':>14}{'Difference':>14}{'Decrease %':>14}")
    for k in ("mse","rmse","mae","r2","baseline_rmse"):
        a,b=old[k],new[k]
        change=f"{(a-b)/a*100:.4f}" if k!="r2" and a!=0 else "-"
        print(f"{k:<18}{a:14.6f}{b:14.6f}{b-a:14.6f}{change:>14}")
    print(f"V2 baseline RMSE - model RMSE: {new['baseline_rmse']-new['rmse']:.6f}")
    print("Condition:", "PASSED" if new["rmse"]<=25 else "FAILED")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=Path.cwd())
    parser.add_argument("--v1",type=Path); parser.add_argument("--v2",type=Path)
    parser.add_argument("--metrics-only",action="store_true",help="Skip dependency-heavy code tests; compare JSON with CSV.")
    args=parser.parse_args()
    if bool(args.v1)!=bool(args.v2): parser.error("Provide both --v1 and --v2, or neither")
    root=args.repo.resolve()
    a,b,t=audit(root)
    if not args.metrics_only:
        test_preprocess(root,a,b,t)
        test_pipeline(root)
        test_lambda(root)
    if args.v1: compare(args.v1,args.v2,t[1])
    else: print("Evaluation JSON not supplied. Metric verification deferred.")
    print("Local audit complete; no AWS jobs or resources changed.")
if __name__=="__main__": main()
