import yfinance as yf

tickers = [
    'NVDA', 'TSLA', 'AAPL'
]
data = {}

for ticker in tickers:
    df = yf.download(ticker, period='6mo', interval='1d')
    data[ticker] = df
