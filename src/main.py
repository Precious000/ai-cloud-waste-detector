from collect_metrics import get_instances, get_cpu_history, save_raw
from preprocess import preprocess
from train_model import train
from predict import predict
from detect_waste import is_waste
from recommend import recommend

def run():
    instances = get_instances()
    for i in instances:
        save_raw(i["id"], get_cpu_history(i["id"]))
        preprocess(i["id"])
        train(i["id"])
        preds = predict(i["id"])

        if is_waste(preds) and i["tags"].get("Environment") != "prod":
            print(i["id"], recommend(preds))

if __name__ == "__main__":
    run()
