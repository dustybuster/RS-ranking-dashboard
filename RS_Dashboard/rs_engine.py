import yfinance as yf
import pandas as pd
import json
from datetime import datetime, timedelta

# Define how many trading days in each timeframe
TIMEFRAMES = {
    "1W": 5,
    "1M": 21,
    "3M": 63,
    "6M": 126,
    "1Y": 252
}

def get_price_change(ticker, lookback_days):
    try:
        end = datetime.today()
        start = end - timedelta(days=lookback_days * 2)  # buffer for weekends
        data = yf.download(ticker, start=start, end=end)
        if len(data) < lookback_days:
            return None
        change_pct = (data['Close'][-1] / data['Close'][-lookback_days] - 1) * 100
        return round(change_pct, 2)
    except Exception as e:
        print(f"Error with {ticker}: {e}")
        return None

def calculate_rs_scores(theme_file):
    with open(theme_file, 'r') as f:
        themes = json.load(f)

    results = []
    for theme, tickers in themes.items():
        for ticker in tickers:
            row = {"Theme": theme, "Ticker": ticker}
            for label, days in TIMEFRAMES.items():
                perf = get_price_change(ticker, days)
                row[label] = perf
            results.append(row)

    df = pd.DataFrame(results)
    return df

if __name__ == "__main__":
    df = calculate_rs_scores("data/tickers_by_theme.json")
    df.to_csv("rs_scores.csv", index=False)
    print(df.head())