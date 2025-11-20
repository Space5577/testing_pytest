from sklearn.metrics import accuracy_score, f1_score

def evaluate_model(y_true, y_pred):
    acc = accuracy_score(y_pred, y_true)
    f1 = f1_score(y_true, y_pred, zero_division= 0)

    return {
        "accuracy": acc,
        "f1-score": f1
    }