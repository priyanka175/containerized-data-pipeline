import pandas as pd

def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # remove rows with missing critical fields
    df = df.dropna(subset=["id", "name"])

    # fix negative salaries
    if "salary" in df.columns:
        df["salary"] = df["salary"].apply(lambda x: x if x and x > 0 else 0)

    # fill missing age
    if "age" in df.columns:
        df["age"] = df["age"].fillna(df["age"].median())

    return df