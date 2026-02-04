def is_waste(predictions, threshold=15):
    low = [p for p in predictions if p < threshold]
    return len(low) >= int(0.8 * len(predictions))
