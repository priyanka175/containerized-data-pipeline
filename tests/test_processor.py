import pandas as pd
from app.processor import transform_data

def test_salary_band():
    df = pd.DataFrame({
        "salary": [90000, 60000, 30000]
    })

    result = transform_data(df)

    assert "salary_band" in result.columns