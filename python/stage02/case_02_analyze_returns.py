from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).parent
CLEAN_FILE = BASE_DIR / "outputs" / "clean_prices.csv"
DAILY_RETURNS_FILE = BASE_DIR / "outputs" / "daily_returns.csv"
CUMULATIVE_RETURNS_FILE = BASE_DIR / "outputs" / "cumulative_returns.csv"
METRICS_FILE = BASE_DIR / "outputs" / "metrics.csv"
CORRELATION_FILE = BASE_DIR / "outputs" / "correlation_matrix.csv"
TRADING_DAYS = 252


def load_clean_prices(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return df.sort_values(["date", "symbol"])


def build_close_matrix(df):
    return df.pivot(index="date", columns="symbol", values="close").sort_index()


def calculate_drawdowns(cumulative_returns):
    wealth = 1 + cumulative_returns
    running_peak = wealth.cummax()
    return wealth / running_peak - 1


def calculate_metrics(daily_returns, cumulative_returns, drawdowns):
    rows = []

    for symbol in daily_returns.columns:
        returns = daily_returns[symbol].dropna()
        total_return = cumulative_returns[symbol].dropna().iloc[-1]
        annualized_volatility = returns.std(ddof=1) * np.sqrt(TRADING_DAYS)
        max_drawdown = drawdowns[symbol].min()

        rows.append(
            {
                "symbol": symbol,
                "total_return": total_return,
                "average_daily_return": returns.mean(),
                "annualized_volatility": annualized_volatility,
                "max_drawdown": max_drawdown,
                "best_day": returns.max(),
                "worst_day": returns.min(),
            }
        )

    return pd.DataFrame(rows)


def main():
    prices = load_clean_prices(CLEAN_FILE)
    close_matrix = build_close_matrix(prices)
    daily_returns = close_matrix.pct_change(fill_method=None)
    cumulative_returns = (1 + daily_returns).cumprod() - 1
    drawdowns = calculate_drawdowns(cumulative_returns)
    metrics = calculate_metrics(daily_returns, cumulative_returns, drawdowns)
    correlation = daily_returns.corr()

    DAILY_RETURNS_FILE.parent.mkdir(parents=True, exist_ok=True)
    daily_returns.to_csv(DAILY_RETURNS_FILE)
    cumulative_returns.to_csv(CUMULATIVE_RETURNS_FILE)
    metrics.to_csv(METRICS_FILE, index=False)
    correlation.to_csv(CORRELATION_FILE)

    print("Metrics")
    print(metrics.to_string(index=False, formatters={
        "total_return": "{:.2%}".format,
        "average_daily_return": "{:.2%}".format,
        "annualized_volatility": "{:.2%}".format,
        "max_drawdown": "{:.2%}".format,
        "best_day": "{:.2%}".format,
        "worst_day": "{:.2%}".format,
    }))
    print(f"Wrote {METRICS_FILE}")
    print(f"Wrote {CORRELATION_FILE}")


if __name__ == "__main__":
    main()
