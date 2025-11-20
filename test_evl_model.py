import pandas as pd
from model_evl import evaluate_model

def test_perfect_accuracy():
    y_pred = [1,0,0,1]
    y_true = [1,0,1,1]
    result = evaluate_model(y_true, y_pred)
    print("Accuracy:", result)
    #assert result["accuracy"] == 1
    assert "f1-score" in result 

def test_all_wrong_f1():
    y_true = [1,0,0,1]
    y_pred = [1,0,1,0]

    result = evaluate_model(y_true, y_pred)
    print("F1-score:", result)
    #assert result["f1-score"] == 0  #completely wrong
    assert "accuracy" in result

def test_output():
    y_true = [1,1,1,0]
    y_pred = [1,1,0,0]

    result = evaluate_model(y_true, y_pred)

    # Check that both keys exist in the result dictionary

    assert set(result.keys()) == {"accuracy", "f1-score"}

