from pathlib import Path

import pandas as pd
import typer
from loguru import logger

from hr_analytics_attrition_performance.config import PROCESSED_DATA_DIR, RAW_DATA_DIR

app = typer.Typer()

DROP_COLS = [
    "EmployeeCount", "Over18", "StandardHours", "EmployeeNumber",  # constant / ID
    "DailyRate", "HourlyRate", "MonthlyRate",                       # noise
]
TEXT_COLS = ["Department", "EducationField", "JobRole", "MaritalStatus"]


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Turn the raw IBM HR attrition data into a model-ready table."""
    df = df.drop(columns=DROP_COLS).copy()

    df["Attrition"] = df["Attrition"].map({"Yes": 1, "No": 0})
    df["OverTime"] = df["OverTime"].map({"Yes": 1, "No": 0})
    df["IsMale"] = (df["Gender"] == "Male").astype(int)
    df = df.drop(columns="Gender")
    df["BusinessTravel"] = df["BusinessTravel"].map(
        {"Non-Travel": 0, "Travel_Rarely": 1, "Travel_Frequently": 2})

    # checks
    assert df.isna().sum().sum() == 0, "mapping produced NaN - unexpected category?"
    text = sorted(df.select_dtypes(include=["object", "str"]).columns)
    assert text == sorted(TEXT_COLS), f"unexpected text columns: {text}"
    return df


@app.command()
def main(
    input_path: Path = RAW_DATA_DIR / "WA_Fn-UseC_-HR-Employee-Attrition.csv",
    output_path: Path = PROCESSED_DATA_DIR / "hr_attrition_clean.csv",
):
    logger.info(f"Reading {input_path}")
    df = clean_data(pd.read_csv(input_path))
    df.to_csv(output_path, index=False)
    logger.success(f"Saved {df.shape} to {output_path}  (attrition rate {df['Attrition'].mean():.3f})")


if __name__ == "__main__":
    app()