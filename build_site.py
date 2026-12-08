"""Build output/index.html from the CSV files and charts made by main.py."""
from pathlib import Path

import pandas as pd

OUTPUT = Path(__file__).resolve().parent / "output"
INDICES = {"sensex": "SENSEX", "bank_nifty": "Bank Nifty"}

STYLE = """
:root{color-scheme:light dark;--bg:#f5f7fa;--ink:#14213d;--up:#087f5b;--down:#c92a2a}
@media(prefers-color-scheme:dark){:root{--bg:#101828;--ink:#e8edf5;--up:#51cf9a;--down:#ff8787}}
body{background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif;max-width:900px;margin:auto;padding:20px}
section{margin:40px 0;border-top:3px solid var(--ink)}
.price{font-size:2.5rem;font-weight:700;margin:0}
.up{color:var(--up)}.down{color:var(--down)}
img{width:100%;background:white}
"""


def section(key, name):
    data = pd.read_csv(OUTPUT / f"{key}_analysis.csv")
    last, previous = data.iloc[-1], data.iloc[-2]
    change = (last["Close"] / previous["Close"] - 1) * 100
    colour = "up" if change >= 0 else "down"
    return f"""<section>
<h2>{name}</h2>
<p class="price">{last['Close']:,.2f}</p>
<p class="{colour}">{change:+.2f}% from the previous session</p>
<p>Data for {str(last['Date'])[:10]}. RSI: {last['RSI_14']:.1f}.
20-day average: {last['SMA_20']:,.2f}. 50-day average: {last['SMA_50']:,.2f}.</p>
<img src="charts/{key}_chart.png" alt="{name} price, RSI and MACD chart">
</section>"""


body = "".join(section(key, name) for key, name in INDICES.items())
(OUTPUT / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SENSEX and Bank Nifty daily analysis</title><style>{STYLE}</style></head>
<body><h1>Daily market analysis</h1>
<p>For learning only, not trading advice. Data from Yahoo Finance may be delayed or incomplete.</p>
{body}</body></html>""", encoding="utf-8")
print("Website built: output/index.html")
