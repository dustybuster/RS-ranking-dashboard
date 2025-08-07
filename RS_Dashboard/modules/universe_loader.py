import pandas as pd
import os

# 🌎 Set your active universe here
active_universe_name = "QQQ"  # Options: "QQQ", "SPY", "R3000", etc.

def load_universe(name=active_universe_name):
    """
    Load ticker list from a specified universe CSV.

    Args:
        name (str): Universe name (matches filename in /universes/ folder)

    Returns:
        List[str]: List of ticker symbols
    """
    path = f"universes/{name}.csv"

    # 🔍 Validate file exists
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Universe file not found: {path}")

    # 📤 Load and clean
    df = pd.read_csv(path)

    if "Ticker" not in df.columns:
        raise ValueError(f"❌ 'Ticker' column missing in {path}")

    tickers = df["Ticker"].dropna().astype(str).str.strip().tolist()

    print(f"🧭 Loaded universe: {name}")
    print(f"✅ Number of tickers: {len(tickers)}")

    return tickers