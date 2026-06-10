import argparse
from csv import DictReader
from pathlib import Path
from statistics import mean, stdev


BASE_DIR = Path(__file__).parent
DEFAULT_INPUT = BASE_DIR / "data" / "prices.csv"
DEFAULT_OUTPUT = BASE_DIR / "outputs" / "summary_report.txt"


def read_prices(path):
    with path.open("r", encoding="utf-8", newline="") as file:
        rows = list(DictReader(file))

    if len(rows) < 2:
        raise ValueError("At least 2 price rows are required.")

    for row in rows:
        row["open"] = float(row["open"])
        row["high"] = float(row["high"])
        row["low"] = float(row["low"])
        row["close"] = float(row["close"])
        row["volume"] = int(row["volume"])

    return rows


def calculate_daily_returns(rows):
    returns = []

    for previous, current in zip(rows, rows[1:]):
        daily_return = (current["close"] - previous["close"]) / previous["close"]
        returns.append(daily_return)

    return returns


def summarize(rows):
    returns = calculate_daily_returns(rows)
    first = rows[0]
    last = rows[-1]
    total_return = (last["close"] - first["close"]) / first["close"]

    return {
        "symbol": first["symbol"],
        "start_date": first["date"],
        "end_date": last["date"],
        "start_close": first["close"],
        "end_close": last["close"],
        "total_return": total_return,
        "average_daily_return": mean(returns),
        "daily_volatility": stdev(returns) if len(returns) > 1 else 0,
        "highest_price": max(row["high"] for row in rows),
        "lowest_price": min(row["low"] for row in rows),
        "average_volume": mean(row["volume"] for row in rows),
    }


def format_percent(value):
    return f"{value * 100:.2f}%"


def build_report(summary):
    return "\n".join(
        [
            "Stage 01 Price Summary",
            "======================",
            f"Symbol: {summary['symbol']}",
            f"Period: {summary['start_date']} to {summary['end_date']}",
            f"Start close: {summary['start_close']:.2f}",
            f"End close: {summary['end_close']:.2f}",
            f"Total return: {format_percent(summary['total_return'])}",
            f"Average daily return: {format_percent(summary['average_daily_return'])}",
            f"Daily volatility: {format_percent(summary['daily_volatility'])}",
            f"Highest price: {summary['highest_price']:.2f}",
            f"Lowest price: {summary['lowest_price']:.2f}",
            f"Average volume: {summary['average_volume']:.0f}",
            "",
        ]
    )


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a simple price summary report.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Input CSV file path.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output report file path.")
    return parser.parse_args()


def main():
    args = parse_args()
    rows = read_prices(args.input)
    summary = summarize(rows)
    report = build_report(summary)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")

    print(report)
    print(f"Report saved to {args.output}")


if __name__ == "__main__":
    main()
