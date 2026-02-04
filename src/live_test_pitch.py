import os
import csv
import pandas as pd
import matplotlib.pyplot as plt
from collect_metrics import get_instances, get_cpu_history, save_raw
from preprocess import preprocess
from train_model import train
from predict import predict
from detect_waste import is_waste
from recommend import recommend

# --- Prepare output files ---
CSV_REPORT = "waste_report_live.csv"
if os.path.exists(CSV_REPORT):
    os.remove(CSV_REPORT)

# --- CSV Header ---
with open(CSV_REPORT, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["InstanceID", "AvgHistoricalCPU", "PredictedAvgCPU", "Recommendation"])

# --- Fetch all instances ---
instances = get_instances()

for i in instances:
    instance_id = i["id"]
    print(f"\nProcessing instance: {instance_id}")

    # Pull live metrics
    metrics = get_cpu_history(instance_id)
    save_raw(instance_id, metrics)

    # Preprocess and train model
    preprocess(instance_id)
    train(instance_id)

    # Predict future CPU
    preds = predict(instance_id, days=30)

    # Calculate averages
    avg_hist = sum([d["Average"] for d in metrics])/len(metrics) if metrics else 0
    pred_avg = preds.mean()

    # Determine recommendation
    rec = recommend(preds)

    # Respect prod instances
    if i.get("tags", {}).get("Environment") == "prod":
        rec = "Protected (prod)"

    # Print recommendation live
    print(f"Avg CPU: {avg_hist:.2f}% | Predicted Avg: {pred_avg:.2f}% | Recommendation: {rec}")

    # Append to CSV report
    with open(CSV_REPORT, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([instance_id, round(avg_hist,2), round(pred_avg,2), rec])

    # --- Plot CPU metrics ---
    df_raw = pd.DataFrame([
        {"Timestamp": d["Timestamp"], "Average": d["Average"]} for d in metrics
    ])
    if not df_raw.empty:
        plt.figure(figsize=(10,4))
        plt.plot(df_raw['Timestamp'], df_raw['Average'], label='Historical CPU')
        plt.plot(range(len(df_raw), len(df_raw)+30), preds, label='Predicted CPU', linestyle='--')
        plt.title(f'Instance {instance_id} CPU Usage & Prediction')
        plt.xlabel('Time')
        plt.ylabel('CPU %')
        plt.legend()
        plt.tight_layout()
        plt.show()
