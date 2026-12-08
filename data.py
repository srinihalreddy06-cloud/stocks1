import pandas as pd
import yfinance as yf


def download_index_data(ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """Download and validate historical OHLCV data for one Yahoo Finance ticker."""
    data = yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
        threads=False,
    )

    if data is None or data.empty:
        raise ValueError(
            f"No historical data returned for {ticker}. "
            "Check your internet connection, ticker, period, or Yahoo Finance availability."
        )

    # Recent yfinance versions can return MultiIndex columns even for one ticker.
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    required_columns = ["Open", "High", "Low", "Close", "Volume"]
    missing = [column for column in required_columns if column not in data.columns]
    if missing:
        raise ValueError(f"Downloaded data is missing columns: {missing}")

    data = data[required_columns].copy()
    data = data.dropna(subset=["Open", "High", "Low", "Close"])
    data.index = pd.to_datetime(data.index)
    data.index.name = "Date"

    if data.empty:
        raise ValueError(f"No usable price rows found for {ticker}.")

    return data
