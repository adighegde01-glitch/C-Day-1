import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------
# Ask user for stock symbol
# ----------------------------
symbol = input("Enter Stock Symbol (Example: TCS.NS): ").upper()

filename = f"data/{symbol}.csv"

# ----------------------------
# Check if file exists
# ----------------------------
if not os.path.exists(filename):
    print("❌ Data file not found!")
    print("Run download_data.py first.")
    exit()

# ----------------------------
# Read CSV file
# ----------------------------
df = pd.read_csv(filename)

# ----------------------------
# Display dataset
# ----------------------------
print("========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== SHAPE ==========")
print(df.shape)

print("\n========== COLUMNS ==========")
print(df.columns)

print("\n========== INFORMATION ==========")
print(df.info())

print("\n========== STATISTICS ==========")
print(df.describe())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# ----------------------------
# Convert Close column to numeric
# ----------------------------
df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

# Remove empty values
df = df.dropna()

# ----------------------------
# Create 20-Day Moving Average
# ----------------------------
df["MA20"] = df["Close"].rolling(window=20).mean()

# ----------------------------
# Graph 1 : Closing Price
# ----------------------------
plt.figure(figsize=(12,6))

plt.plot(df["Close"], label="Close Price")

plt.title(f"{symbol} Closing Price")
plt.xlabel("Trading Days")
plt.ylabel("Closing Price (₹)")
plt.grid(True)
plt.legend()

plt.show()

# ----------------------------
# Graph 2 : Close Price vs MA20
# ----------------------------
plt.figure(figsize=(12,6))

plt.plot(df["Close"], label="Close Price")
plt.plot(df["MA20"], label="20-Day Moving Average")

plt.title(f"{symbol} Close Price vs 20-Day Moving Average")
plt.xlabel("Trading Days")
plt.ylabel("Price (₹)")
plt.grid(True)
plt.legend()

plt.show()