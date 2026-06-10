from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "raw_prices.csv"
OUTPUT_FILE = BASE_DIR / "outputs" / "clean_prices.csv"


def load_raw_prices(path):
    return pd.read_csv(path)


def clean_prices(df):
    cleaned = df.copy()
    cleaned["date"] = pd.to_datetime(cleaned["date"])

    numeric_columns = ["open", "high", "low", "close", "volume"]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned = cleaned.sort_values(["symbol", "date"])
    cleaned = cleaned.drop_duplicates(subset=["date", "symbol"], keep="first")
    cleaned[numeric_columns] = cleaned.groupby("symbol")[numeric_columns].ffill()
    cleaned = cleaned.dropna(subset=numeric_columns)

    return cleaned


def main():
    raw = load_raw_prices(INPUT_FILE)
    cleaned = clean_prices(raw)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(OUTPUT_FILE, index=False)

    print(f"Raw rows: {len(raw)}")
    print(f"Clean rows: {len(cleaned)}")
    print(f"Symbols: {', '.join(sorted(cleaned['symbol'].unique()))}")
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
