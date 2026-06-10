from csv import DictReader, DictWriter
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "prices.csv"
OUTPUT_FILE = BASE_DIR / "outputs" / "daily_returns.csv"


def read_prices(path):
    with path.open("r", encoding="utf-8", newline="") as file:
        rows = list(DictReader(file))

    for row in rows:
        row["close"] = float(row["close"])

    return rows


def calculate_returns(rows):
    results = []
    previous_close = None

    for row in rows:
        close = row["close"]
        daily_return = None

        if previous_close is not None:
            daily_return = (close - previous_close) / previous_close

        results.append(
            {
                "date": row["date"],
                "symbol": row["symbol"],
                "close": f"{close:.2f}",
                "daily_return": "" if daily_return is None else f"{daily_return:.6f}",
            }
        )
        previous_close = close

    return results


def write_returns(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["date", "symbol", "close", "daily_return"]

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows = read_prices(DATA_FILE)
    returns = calculate_returns(rows)
    write_returns(OUTPUT_FILE, returns)
    print(f"Wrote {len(returns)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
