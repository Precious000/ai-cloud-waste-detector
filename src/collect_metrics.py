import boto3
from datetime import datetime, timedelta
import pandas as pd

ec2 = boto3.client("ec2")
cw = boto3.client("cloudwatch")

def get_instances():
    instances = []
    response = ec2.describe_instances()
    for r in response["Reservations"]:
        for i in r["Instances"]:
            instances.append({
                "id": i["InstanceId"],
                "tags": {t["Key"]: t["Value"] for t in i.get("Tags", [])}
            })
    return instances

def get_cpu_history(instance_id, days=90):
    end = datetime.utcnow()
    start = end - timedelta(days=days)

    data = cw.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        StartTime=start,
        EndTime=end,
        Period=86400,
        Statistics=["Average"]
    )
    return sorted(data["Datapoints"], key=lambda x: x["Timestamp"])

def save_raw(instance_id, datapoints):
    df = pd.DataFrame([
        {"day": d["Timestamp"], "cpu": d["Average"]}
        for d in datapoints
    ])
    df.to_csv(f"data/raw/{instance_id}.csv", index=False)
