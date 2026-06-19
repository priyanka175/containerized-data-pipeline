import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # add derived field
    df["salary_band"] = df["salary"].apply(
        lambda x: "high" if x > 80000 else "medium" if x > 50000 else "low"
    )

    return df


def generate_summary(df: pd.DataFrame) -> dict:
    return {
        "total_records": len(df),
        "avg_salary": float(df["salary"].mean()),
        "departments": df["department"].value_counts().to_dict()
    }