
from pathlib import Path

# Import modules directly from the repository root
from data import download_index_data
from indicators import add_indicators
from analysis import print_market_summary
from charts import save_chart


# Analysis settings
PERIOD = "1y"
INTERVAL = "1d"

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "output"
CHART_DIR = OUTPUT_DIR / "charts"

INDICES = {
    "SENSEX": "^BSESN",
    "BANK_NIFTY": "^NSEBANK",
}


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("HISTORICAL MARKET ANALYSIS")
    print("=" * 60)
    print(f"Period: {PERIOD} | Interval: {INTERVAL}")
    print("Source: Yahoo Finance (via yfinance)")
    print("Educational analysis, not a trading recommendation.\n")

    successful = 0

    for index_name, ticker in INDICES.items():
        print(f"\nDownloading {index_name} ({ticker})...")

        try:
            data = download_index_data(
                ticker,
                period=PERIOD,
                interval=INTERVAL
            )

            data = add_indicators(data)

            csv_path = OUTPUT_DIR / f"{index_name.lower()}_analysis.csv"
            chart_path = CHART_DIR / f"{index_name.lower()}_chart.png"

            data.to_csv(csv_path)
            save_chart(data, index_name, chart_path)
            print_market_summary(data, index_name)

            print(f"CSV saved: {csv_path}")
            print(f"Chart saved: {chart_path}")

            successful += 1

        except Exception as error:
            print(f"Could not analyse {index_name}: {error}")

    print("\n" + "=" * 60)
    print(f"Analysis completed: {successful}/{len(INDICES)} indices successful.")
    print("=" * 60)

    if successful < len(INDICES):
        raise RuntimeError("Analysis failed for one or more indices.")


if __name__ == "__main__":
    main()

