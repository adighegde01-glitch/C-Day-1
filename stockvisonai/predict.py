# ==========================================
# StockVision AI - Day 8
# Predict Stock Price (Multi-Stock)
# ==========================================

import joblib
import pandas as pd
import os

print("==========================================")
print("      STOCKVISION AI PREDICTION")
print("==========================================")

# ==========================================
# Enter Stock Symbol
# ==========================================
stock = input("Enter Stock Symbol: ").upper()

# ==========================================
# Model Paths
# ==========================================
linear_model_path = f"models/{stock}_linear.pkl"
rf_model_path = f"models/{stock}_rf.pkl"

# ==========================================
# Check Models
# ==========================================
if not os.path.exists(linear_model_path):
    print("\n❌ Linear Regression model not found!")
    print("Please train the model first.")
    exit()

if not os.path.exists(rf_model_path):
    print("\n❌ Random Forest model not found!")
    print("Please train the model first.")
    exit()

# ==========================================
# Load Models
# ==========================================
linear_model = joblib.load(linear_model_path)
rf_model = joblib.load(rf_model_path)

print("\n✅ Models Loaded Successfully!")

# ==========================================
# User Input
# ==========================================
open_price = float(input("\nEnter Open Price   : "))
high_price = float(input("Enter High Price   : "))
low_price = float(input("Enter Low Price    : "))
volume = int(input("Enter Volume       : "))

# ==========================================
# Create DataFrame
# ==========================================
new_data = pd.DataFrame({
    "Open": [open_price],
    "High": [high_price],
    "Low": [low_price],
    "Volume": [volume]
})

# ==========================================
# Predict Using Both Models
# ==========================================
linear_prediction = linear_model.predict(new_data)[0]
rf_prediction = rf_model.predict(new_data)[0]

# ==========================================
# Select Best Model
# ==========================================
# Random Forest is selected because it showed
# better performance during model evaluation.

predicted_price = rf_prediction
model_used = "Random Forest"

# ==========================================
# Buy / Hold / Sell Logic
# ==========================================

change_percent = ((predicted_price - open_price) / open_price) * 100

if change_percent > 1:
    recommendation = "BUY ✅"

elif change_percent < -1:
    recommendation = "SELL 🔴"

else:
    recommendation = "HOLD 🟡"

# ==========================================
# Final Output
# ==========================================

print("\n==========================================")
print("         STOCKVISION AI RESULT")
print("==========================================")

print(f"Stock Symbol          : {stock}")
print(f"Model Used            : {model_used}")
print(f"Current Open Price    : ₹ {open_price:.2f}")
print(f"Predicted Close Price : ₹ {predicted_price:.2f}")
print(f"Expected Change       : {change_percent:.2f}%")
print(f"Recommendation        : {recommendation}")

print("==========================================")