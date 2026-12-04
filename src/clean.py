import pandas as pd
from typing import Any

DEPT = {"sales": "Sales", "r&d": "R&D", "hr": "HR", "finance": "Finance", "it": "IT"}

def to_bool(value: object) -> bool | None:
    s = str(value).strip().lower()
    if s in {"y", "yes"}:
        return True
    if s in {"n", "no"}:
        return False
    return None

def parse_income(value: Any) -> float | None:
    if pd.isna(value): 
        return None
    return float(str(value).replace("$", "").replace(",", "").strip())

def parse_date(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce", format="%m/%d/%Y")

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    df["department"] = df["department"].str.strip().str.lower().map(DEPT)
    df["monthly_income"] = df["monthly_income"].map(parse_income)
    df["hire_date"] = parse_date(df["hire_date"])
    df["overtime"] = df["overtime"].map(to_bool)
    df["attrition"] = df["attrition"].map(to_bool)
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df.loc[~df["age"].between(18, 70), "age"] = pd.NA
    df["satisfaction"] = pd.to_numeric(df["satisfaction"], errors="coerce")
    df.loc[~df["satisfaction"].between(1, 4), "satisfaction"] = pd.NA
    df["monthly_income"] = df["monthly_income"].fillna(
        df.groupby("department")["monthly_income"].transform("median")
    )
    df["age"] = df["age"].fillna(df["age"].median())
    return df.reset_index(drop=True)

