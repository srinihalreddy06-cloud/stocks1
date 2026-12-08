import pandas as pd


def add_indicators(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of OHLCV data with SMA, RSI and MACD indicators."""
    result = data.copy()
    close = result["Close"]

    # Simple moving averages
    result["SMA_20"] = close.rolling(window=20).mean()
    result["SMA_50"] = close.rolling(window=50).mean()

    # RSI using Wilder-style exponential smoothing
    change = close.diff()
    gain = change.clip(lower=0)
    loss = -change.clip(upper=0)

    average_gain = gain.ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()
    average_loss = loss.ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()

    relative_strength = average_gain / average_loss
    rsi = 100 - (100 / (1 + relative_strength))

    # Handle edge cases where price only rises or only falls in the lookback.
    rsi = rsi.mask((average_loss == 0) & (average_gain > 0), 100)
    rsi = rsi.mask((average_gain == 0) & (average_loss > 0), 0)
    result["RSI_14"] = rsi

    # MACD: 12-period EMA minus 26-period EMA; signal is 9-period EMA of MACD.
    ema_12 = close.ewm(span=12, adjust=False).mean()
    ema_26 = close.ewm(span=26, adjust=False).mean()
    result["MACD"] = ema_12 - ema_26
    result["MACD_Signal"] = result["MACD"].ewm(span=9, adjust=False).mean()
    result["MACD_Histogram"] = result["MACD"] - result["MACD_Signal"]

    return result
