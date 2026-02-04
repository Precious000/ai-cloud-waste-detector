def recommend(predictions):
    avg = sum(predictions) / len(predictions)
    if avg < 10:
        return "Terminate"
    if avg < 20:
        return "Downsize"
    return "No action"
