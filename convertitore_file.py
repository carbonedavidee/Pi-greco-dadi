import pandas as pd
from pathlib import Path

INPUT_FILE = "coinflip-stats.xlsx"
OUTPUT_FILE = "landed.txt"

df = pd.read_excel(
    INPUT_FILE,
    sheet_name="10k FLIPS",
    header=1
)

values = (
    df["LANDED"]
    .dropna()
    .astype(str)
    .str.strip()
)

Path(OUTPUT_FILE).write_text(
    ",".join(values),
    encoding="utf-8"
)

print(f"Creato {OUTPUT_FILE}")