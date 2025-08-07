import pandas as pd
import yfinance as yf
import sys
import os

# 🧠 Percent change calculator
def calc_pct_change(df, periods):
    try:
        # Ensure there are enough rows to calculate the percent change
        if len(df) < periods:
            print(f"Not enough data to calculate percent change for period {periods}")
            return None
        # Explicit float conversion avoids Series ambiguity
        return float(df['Close'].iloc[-1]) / float(df['Close'].iloc[-periods]) * 100 - 100
    except Exception as e:
        print(f"Error calculating percent change: {e}")
        return None

# 🧪 Tickers and benchmark
from modules.universe_loader import load_universe, active_universe_name
tickers = load_universe()
benchmark = 'SPY'

# 📆 Timeframes (trading days)
timeframes = {
    '1W': 5,
    '1M': 21,
    '3M': 63,
    '6M': 126,
    '1Y': 252
}

# 📊 Results bucket
results = []

from datetime import datetime, timedelta

max_days = max(timeframes.values()) + 100  # buffer for safety
start_date = (datetime.today() - timedelta(days=max_days)).strftime("%Y-%m-%d")


# Ticker performance loop (does not use benchmark for now)
for ticker in tickers:
    df = yf.download(ticker, period="400d", interval='1d') # if time frame fails. make period longer
    if df.empty:
        continue

    row = {'Ticker': ticker}
    for label, period in timeframes.items():
        try:
            ticker_pct = calc_pct_change(df, period)
            if ticker_pct is not None:
                row[f'{label} Perf'] = round(ticker_pct, 2)
                print(f"{ticker} {label} Perf: {round(ticker_pct, 2)}")
            else:
                row[f'{label} Perf'] = None
                print(f"⚠️ Unable to compute {label} Perf for {ticker}")
        except Exception as e:
            row[f'{label} Perf'] = None
            print(f"{ticker} failed for {label}: {e}")
    results.append(row)

# 💾 Export to CSV
output = pd.DataFrame(results)
print("🧾 Final DataFrame preview:\n", output.head())

# Ensure 'outputs' directory exists
os.makedirs("outputs", exist_ok=True)

# Sort and export rankings for each timeframe
for label in timeframes.keys():
    sorted_df = output.sort_values(by=f"{label} Perf", ascending=False, na_position='last')
    sorted_df = sorted_df[['Ticker', f"{label} Perf"]]
    sorted_df.to_csv(f"outputs/{active_universe_name}_{label}_ranking.csv", index=False)
    print(f"✅ {label} ranking exported successfully.")

# Optionally, still export the full dashboard
if not output.empty:
    # Assign integer rank for each timeframe (1 = best)
    for label in timeframes.keys():
        col = f"{label} Perf"
        # Rank: 1 = best performer
        output[f"{label} Rank"] = output[col].rank(method='min', ascending=False).astype('Int64')
    output.to_csv(f"outputs/{active_universe_name}_rs_dashboard.csv", index=False)
    print("✅ RS dashboard exported successfully.")
else:
    print("⚠️ No data to export. DataFrame is empty.")