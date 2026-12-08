from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def save_chart(data: pd.DataFrame, index_name: str, output_path: Path) -> None:
    """Save a three-panel chart: close/SMA lines, RSI and MACD."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    figure, (price_axis, rsi_axis, macd_axis) = plt.subplots(
        3,
        1,
        figsize=(13, 10),
        sharex=True,
        gridspec_kw={"height_ratios": [3, 1, 1]},
    )

    price_axis.plot(data.index, data["Close"], label="Close", linewidth=1.4)
    price_axis.plot(data.index, data["SMA_20"], label="SMA 20", linewidth=1.1)
    price_axis.plot(data.index, data["SMA_50"], label="SMA 50", linewidth=1.1)
    price_axis.set_title(f"{index_name} — Historical Price and Indicators")
    price_axis.set_ylabel("Index value")
    price_axis.grid(True, alpha=0.25)
    price_axis.legend()

    rsi_axis.plot(data.index, data["RSI_14"], label="RSI 14", linewidth=1.1)
    rsi_axis.axhline(70, linestyle="--", linewidth=0.9)
    rsi_axis.axhline(30, linestyle="--", linewidth=0.9)
    rsi_axis.set_ylabel("RSI")
    rsi_axis.set_ylim(0, 100)
    rsi_axis.grid(True, alpha=0.25)
    rsi_axis.legend()

    macd_axis.plot(data.index, data["MACD"], label="MACD", linewidth=1.1)
    macd_axis.plot(data.index, data["MACD_Signal"], label="Signal", linewidth=1.1)
    macd_axis.bar(data.index, data["MACD_Histogram"], label="Histogram", alpha=0.4)
    macd_axis.axhline(0, linewidth=0.8, color="gray")
    macd_axis.set_ylabel("MACD")
    macd_axis.grid(True, alpha=0.25)
    macd_axis.legend()

    figure.tight_layout()
    figure.savefig(output_path, dpi=150)
    plt.close(figure)
