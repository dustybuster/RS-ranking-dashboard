from .universe_loader import load_universe

# 🌎 Automatically resolved universe
active_universe_name = "QQQ"

# 🎯 Benchmark remains fixed (or can be env-driven too)
benchmark = "SPY"

# ⏱ Relative Strength timeframes (trading days)
timeframes = {
    "1W": 5,
    "1M": 21,
    "3M": 63,
    "6M": 126,
    "1Y": 252
}