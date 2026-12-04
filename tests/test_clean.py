import pandas as pd

from src.clean import clean, parse_income, to_bool

def test_parse_income():
    assert parse_income("$5,200") == 5200


def test_to_bool():
    assert to_bool("yes") is True
    assert to_bool("N") is False

def test_no_duplicates():
    df = clean(pd.read_csv("data/raw/hr_raw.csv"))
    assert df["employee_id"].is_unique

def test_age_in_range():
    df = clean(pd.read_csv("data/raw/hr_raw.csv"))
    assert df["age"].between(18, 70).all()