import pandas as pd
from app.validator import validate_data

def test_validate_data_removes_null_names():
    df = pd.DataFrame({
        "id": [1, 2],
        "name": ["Alice", None],
        "salary": [100, 200]
    })

    result = validate_data(df)

    assert len(result) == 1