import yfinance as yf
from datetime import datetime, timedelta

def fetch_data(symbol, timeframes, interval='1d'):
    # Calculate max lookback needed
    max_days = max(timeframes.values()) + 50  # buffer
    start_date = (datetime.today() - timedelta(days=max_days)).strftime("%Y-%m-%d")
    
    df = yf.download(symbol, start=start_date, interval=interval)
    return df if not df.empty else None