
import os
import pandas as pd
from modules.config import active_universe_name
import streamlit as st

BASE_DIR = os.getcwd()
csv_path = os.path.join(BASE_DIR, "outputs", f"{active_universe_name}_rs_dashboard.csv")


print("Working directory:", os.getcwd())
print("CSV path:", csv_path)
print("File exists?", os.path.exists(csv_path))







print("CSV Path", csv_path)
if not os.path.exists(csv_path):
    st.error(f"❌ RS dashboard CSV not found at {csv_path}. Please run the calculation script first.")
    st.stop()


df = pd.read_csv(csv_path)

# 📥 Load your RS dashboard CSV

df = pd.read_csv(f"outputs/{active_universe_name}_rs_dashboard.csv")
df.set_index("Ticker", inplace=True)

performance_cols = [col for col in df.columns if "Perf" in col]

st.title("🏆 Top 20 Relative Strength Leaders")
st.markdown(f"Universe: **{active_universe_name}**")

# 🧹 Exclude rank columns from selector
performance_cols = [col for col in df.columns if "rank" not in col.lower()]

# 🎛 Timeframe selector using filtered columns
selected_timeframes = st.multiselect("Select Timeframes", performance_cols, default=performance_cols)




# 🧮 Display rankings for each selected timeframe
for col in selected_timeframes:
    st.subheader(f"📈 {col} RS Rankings")

    # 🧹 Clean, round, sort
    rs_values = df[col].round(0).sort_values(ascending=False)
    leaderboard = rs_values.head(20).reset_index()
    leaderboard.columns = ["Ticker", f"{col} RS (%)"]

     # Label rows 1-20 instead of 0-19
    leaderboard.index = leaderboard.index + 1

    # 📋 Show table
    st.dataframe(leaderboard, use_container_width=True)