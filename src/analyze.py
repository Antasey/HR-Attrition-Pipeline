from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

def attrition_by(df: pd.DataFrame, col: str) -> pd.Series:
    return (df.groupby(col)["attrition"].mean() * 100).round(1).sort_values(ascending=False)

def summary_table(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("department").agg(
        headcount=("employee_id", "count"),
        attrition_pct=("attrition", lambda s: round(s.mean() * 100, 1)),
        median_income=("monthly_income", "median"),
    ).sort_values(by="headcount", ascending=False)

def save_charts(df: pd.DataFrame, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for col in ["department", "overtime"]:
        ax = attrition_by(df, col).plot.bar(title=f"Attrition Rate by {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Attrition Rate (%)")
        plt.tight_layout()
        plt.savefig(out / f"{col}_attrition.png")
        plt.close()


