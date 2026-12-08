# Market Analysis — SENSEX & BANK NIFTY

A beginner-friendly Python project for **historical daily market analysis** of:
- SENSEX (`^BSESN`)
- BANK NIFTY (`^NSEBANK`)

It downloads historical OHLCV data from Yahoo Finance using `yfinance`, calculates common technical indicators, prints a simple trend summary, and saves CSV reports and charts.

> **Important:** This is an educational analysis tool, not a trading system. Yahoo Finance data may be delayed, incomplete, adjusted, or different from official exchange data. Do not use the output alone to make trading decisions.

## 1. Project structure

```text
stocks1/
├── .github/workflows/daily-analysis.yml
├── main.py
├── data.py
├── indicators.py
├── analysis.py
├── charts.py
├── requirements.txt
├── README.md
└── output/          (created when you run main.py)
    └── charts/
```

## 2. Setup on Windows

Open the project folder in VS Code. In the terminal, run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, you can run the project without activating the environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## 3. Run

```powershell
python main.py
```

By default, the project downloads one year of daily data. You can change the period and interval near the top of `main.py`.

## 4. Indicators included

- SMA 20: average closing price over the latest 20 trading sessions.
- SMA 50: average closing price over the latest 50 trading sessions.
- RSI 14: momentum indicator, commonly interpreted around 30 and 70.
- MACD (12, 26, 9): momentum/trend indicator and signal line.

The program reports the indicator values and gives a basic trend description. These are descriptive signals, not guaranteed predictions.

## 5. Output

After a successful run, the `output/` folder contains:
- One CSV file per index with historical prices and indicators.
- One PNG chart per index showing closing price, SMA 20 and SMA 50, plus RSI.

Generated output files are ignored by Git so the repository stays focused on source code. You can still view them locally.

## 6. Data source and limitations

Data is retrieved from Yahoo Finance via the `yfinance` Python package. This project does not connect to Groww, does not access live Groww quotes, and does not place orders.

Before relying on any analysis, independently verify prices and market dates against an official exchange or trusted broker source. Historical results do not guarantee future performance.


## 7. Run automatically every weekday with GitHub Actions

The repository includes `.github/workflows/daily-analysis.yml`. After you upload and commit the project to the repository's default branch, GitHub Actions will run the analysis on weekdays at approximately **3:45 PM India time** (10:15 UTC). It also supports manual runs.

To use it:

1. Open the repository on GitHub.
2. Select the **Actions** tab.
3. Open **Daily Market Analysis**.
4. Select **Run workflow** to start a manual run, or wait for the scheduled run.
5. Open a completed run and download the `market-analysis-...` artifact to get the CSV reports and charts.

GitHub scheduled workflows use UTC and may be delayed during busy periods. They run Monday to Friday, including exchange holidays; on a market holiday, the downloaded data may simply end at the previous trading session. The workflow does not place orders or send trading alerts.
