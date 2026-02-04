import joblib
import pandas as pd
import numpy as np

def predict(instance_id, days=30):
    df = pd.read_csv(f"data/processed/{instance_id}.csv")
    model = joblib.load(f"models/{instance_id}.joblib")

    start = df["day_index"].max() + 1
    future = pd.DataFrame([[start + i] for i in range(days)], columns=["day_index"])
    return model.predict(future)

