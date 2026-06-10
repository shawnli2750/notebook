from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).parent
CLEAN_FILE = BASE_DIR / "outputs" / "clean_prices.csv"
CUMULATIVE_RETURNS_FILE = BASE_DIR / "outputs" / "cumulative_returns.csv"
CHARTS_DIR = BASE_DIR / "charts"


def save_line_chart(df, title, ylabel, output_file):
    ax = df.plot(figsize=(10, 5), linewidth=2)
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    ax.legend(title="Symbol")
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    plt.close()


def main():
    prices = pd.read_csv(CLEAN_FILE, parse_dates=["date"])
    close_matrix = prices.pivot(index="date", columns="symbol", values="close").sort_index()
    cumulative_returns = pd.read_csv(CUMULATIVE_RETURNS_FILE, parse_dates=["date"], index_col="date")

    wealth = 1 + cumulative_returns
    drawdowns = wealth / wealth.cummax() - 1

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    save_line_chart(close_matrix, "Price Curves", "Close Price", CHARTS_DIR / "price_curves.png")
    save_line_chart(cumulative_returns, "Cumulative Returns", "Return", CHARTS_DIR / "cumulative_returns.png")
    save_line_chart(drawdowns, "Drawdowns", "Drawdown", CHARTS_DIR / "drawdowns.png")

    print(f"Wrote {CHARTS_DIR / 'price_curves.png'}")
    print(f"Wrote {CHARTS_DIR / 'cumulative_returns.png'}")
    print(f"Wrote {CHARTS_DIR / 'drawdowns.png'}")


if __name__ == "__main__":
    main()
