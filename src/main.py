from pathlib import Path

import pandas as pd

from src.clean import clean
from src.analyze import save_charts, summary_table

ROOT = Path(__file__).resolve().parent.parent

def main() -> None:
    raw = pd.read_csv(ROOT / "data/raw/hr_raw.csv")
    df = clean(raw)
    out = ROOT / "output"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "hr_clean.csv", index=False)
    summary_table(df).to_csv(out / "summary_table.csv")
    save_charts(df, out)
    print(f"{len(raw)} raw rows -> {len(df)} clean rows")


if __name__ == "__main__":
    main()

