import pandas as pd
import numpy as np

def preprocess(instance_id):
    df = pd.read_csv(f"data/raw/{instance_id}.csv")
    df.dropna(inplace=True)
    df["day_index"] = np.arange(len(df))
    df.to_csv(f"data/processed/{instance_id}.csv", index=False)
