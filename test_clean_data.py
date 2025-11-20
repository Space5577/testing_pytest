import pandas as pd
from data_cleaning import clean_data

def test_remove_duplicate():
    df = pd.DataFrame({
        "name": ["A", "A", "B"],
        "age": [20,20,30]
    })
    cleaned = clean_data(df)

    #after removing duplicates, only 2 rows should remain
    assert len(cleaned) == 2
    assert cleaned.iloc[0]["name"] == "A"
    assert cleaned.duplicated().sum() == 0

def test_row_count_decreases():
    df = pd.DataFrame({
        "name": ["A", "A", None],
        "age": [20, 20, 30]
    })
    cleaned = clean_data(df)

    # Original rows = 3 → cleaned rows must be less than 3
    assert len(cleaned) < len(df)