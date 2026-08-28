# ==========================================
# StockVision AI - Day 9
# Live Stock Price Prediction
# ==========================================

import yfinance as yf
import joblib
import pandas as pd
import os

print("==========================================")
print("       STOCKVISION AI - LIVE")
print("==========================================")

# ==========================================
# Enter Stock Symbol
# ==========================================
stock = input("Enter Stock Symbol : ").upper()

# ==========================================
# Load Model
# ==========================================
model_path = f"models/{stock}_rf.pkl"

if not os.path.exists(model_path):
    print("\n❌ Model not found!")
    print("Train and save the model first.")
    exit()

model = joblib.load(model_path)

print("\n✅ Model Loaded Successfully!")

# ==========================================
# Download Latest Market Data
# ==========================================
print("\nDownloading Live Market Data...")

data = yf.download(
    stock,
    period="5d",
    interval="1d",
    progress=False,
    auto_adjust=False
)

# Flatten MultiIndex if needed
if hasattr(data.columns, "levels"):
    data.columns = data.columns.get_level_values(0)

if data.empty:
    print("❌ Unable to download market data.")
    exit()

latest = data.iloc[-1]

open_price = float(latest["Open"])
high_price = float(latest["High"])
low_price = float(latest["Low"])
current_price = float(latest["Close"])
volume = int(latest["Volume"])

# ==========================================
# Create Input Data
# ==========================================
new_data = pd.DataFrame({
    "Open": [open_price],
    "High": [high_price],
    "Low": [low_price],
    "Volume": [volume]
})

# ==========================================
# Predict
# ==========================================
predicted_price = model.predict(new_data)[0]

# ==========================================
# Calculate Change
# ==========================================
change_percent = ((predicted_price - current_price) / current_price) * 100

if change_percent > 1:
    recommendation = "BUY ✅"
elif change_percent < -1:
    recommendation = "SELL 🔴"
else:
    recommendation = "HOLD 🟡"

# ==========================================
# Display Result
# ==========================================
print("\n==========================================")
print("         STOCKVISION AI RESULT")
print("==========================================")

print(f"Stock Symbol          : {stock}")
print(f"Current Market Price  : ₹ {current_price:.2f}")
print(f"Today's Open Price    : ₹ {open_price:.2f}")
print(f"Today's High Price    : ₹ {high_price:.2f}")
print(f"Today's Low Price     : ₹ {low_price:.2f}")
print(f"Today's Volume        : {volume:,}")

print("------------------------------------------")

print(f"Predicted Close Price : ₹ {predicted_price:.2f}")
print(f"Expected Change       : {change_percent:.2f}%")
print(f"Recommendation        : {recommendation}")

print("==========================================")