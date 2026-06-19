import pandas as pd
import os
import json

from validator import validate_data
from processor import transform_data, generate_summary

INPUT_FILE = "data/input.csv"
OUTPUT_FILE = "output/cleaned.csv"
SUMMARY_FILE = "output/summary.json"


def run_pipeline():
    print("Starting data pipeline...")

    df = pd.read_csv(INPUT_FILE)

    df = validate_data(df)
    df = transform_data(df)

    os.makedirs("output", exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    summary = generate_summary(df)
    with open(SUMMARY_FILE, "w") as f:
        json.dump(summary, f, indent=2)

    print("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()