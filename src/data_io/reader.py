import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
def load_json(name: str) -> pd.DataFrame:
    return pd.read_json(DATA_DIR / f"{name}.json")

if __name__ == "__main__":
    print(load_json('skus').head())