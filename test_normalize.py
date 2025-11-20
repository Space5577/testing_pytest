import pandas as pd
from clean_normalize import normalize_column
import pytest

def test_normalized_values_between_0_1():
    df = pd.DataFrame({"age": [10, 20, 30, 40, 25]})
    normalized_df = normalize_column(df, "age")

    #All values must be between 0 & 1
    assert normalized_df["age"].between(0,1).all()

def test_length_matches_input():
    df = pd.DataFrame({"age": [10, 20, 30, 40, 25]})
    normalized_df = normalize_column(df, "age")

    # length should be the same
    assert len(normalized_df["age"]) == len(df["age"])

def test_invalid_column_raises_keyerror():
    df = pd.DataFrame({"age": [10, 20, 30, 40, 25]})
    
    # calling with a wrong column name should rais KeyError
    with pytest.raises(KeyError):
        normalize_column(df, "height")


