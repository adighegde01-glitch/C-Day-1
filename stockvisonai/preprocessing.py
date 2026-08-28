# ==========================================
# StockVision AI - Day 4
# Data Preprocessing (Multi-Stock)
# ==========================================

import pandas as pd

# ------------------------------------------
# Enter Stock Symbol
# ------------------------------------------
stock = input("Enter Stock Symbol (Example: TCS.NS): ").upper()

# Read Dataset
df = pd.read_csv(f"data/{stock}.csv")

print("\n========== DATASET ==========")
print(df.head())

# ------------------------------------------
# Features (Input)
# ------------------------------------------
X = df[["Open", "High", "Low", "Volume"]]

# ------------------------------------------
# Target (Output)
# ------------------------------------------
y = df["Close"]

print("\n========== FEATURES (X) ==========")
print(X.head())

print("\n========== TARGET (y) ==========")
print(y.head())