def normalize_column(df, column):
    if column not in df.columns:
        raise KeyError(f"{column} does not exist!")
    
    col = df[column]

    # min-max normalization

    min_val = col.min()
    max_val = col.max()

    normalized = (col - min_val)/(max_val - min_val)

    df[column] = normalized

    return df

