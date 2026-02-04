import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

def train(instance_id):
    df = pd.read_csv(f"data/processed/{instance_id}.csv")
    X = df[["day_index"]]
    y = df["cpu"]
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, f"models/{instance_id}.joblib")
