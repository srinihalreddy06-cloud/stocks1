import pandas as pd


def _number(value) -> str:
    if pd.isna(value):
        return "Not available yet"
    return f"{value:,.2f}"


def print_market_summary(data: pd.DataFrame, index_name: str) -> None:
    """Print the latest available indicator values and a cautious summary."""
    latest = data.iloc[-1]

    close = latest["Close"]
    sma_20 = latest["SMA_20"]
    sma_50 = latest["SMA_50"]
    rsi = latest["RSI_14"]
    macd = latest["MACD"]
    macd_signal = latest["MACD_Signal"]

    print("\n" + "-" * 60)
    print(f"{index_name} — LATEST AVAILABLE SESSION")
    print("-" * 60)
    print(f"Date:          {data.index[-1].date()}")
    print(f"Close:         {_number(close)}")
    print(f"SMA 20:        {_number(sma_20)}")
    print(f"SMA 50:        {_number(sma_50)}")
    print(f"RSI 14:        {_number(rsi)}")
    print(f"MACD:          {_number(macd)}")
    print(f"MACD Signal:   {_number(macd_signal)}")

    # Basic trend description based on moving averages.
    if pd.isna(sma_20) or pd.isna(sma_50):
        trend = "Not enough data to assess the 20/50-session moving averages."
    elif close > sma_20 and sma_20 > sma_50:
        trend = "Bullish alignment: close > SMA 20 > SMA 50."
    elif close < sma_20 and sma_20 < sma_50:
        trend = "Bearish alignment: close < SMA 20 < SMA 50."
    else:
        trend = "Mixed alignment: moving averages do not show a clear direction."

    print(f"\nMoving-average view: {trend}")

    if pd.isna(rsi):
        print("RSI view: Not enough data.")
    elif rsi >= 70:
        print("RSI view: Above 70 — traditionally considered overbought territory.")
    elif rsi <= 30:
        print("RSI view: Below 30 — traditionally considered oversold territory.")
    else:
        print("RSI view: Between 30 and 70.")

    if pd.isna(macd) or pd.isna(macd_signal):
        print("MACD view: Not enough data.")
    elif macd > macd_signal:
        print("MACD view: MACD is above its signal line (positive momentum indication).")
    else:
        print("MACD view: MACD is below its signal line (weaker momentum indication).")

    print("\nReminder: indicators describe past price behaviour; they do not predict "
          "the next move with certainty.")
