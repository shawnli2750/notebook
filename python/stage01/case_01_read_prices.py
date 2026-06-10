from csv import DictReader
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "prices.csv"


def read_prices(path):
    with path.open("r", encoding="utf-8", newline="") as file:
        return list(DictReader(file))


def print_rows(rows, limit=10):
    for index, row in enumerate(rows[:limit], start=1):
        print(
            f"{index:02d} {row['date']} {row['symbol']} "
            f"open={row['open']} close={row['close']} volume={row['volume']}"
        )


def main():
    rows = read_prices(DATA_FILE)
    print(f"Loaded {len(rows)} rows from {DATA_FILE}")
    print_rows(rows)


if __name__ == "__main__":
    main()
