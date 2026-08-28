# ==========================================
# StockVision AI - Day 7
# Save Machine Learning Model (Multi-Stock)
# ==========================================

import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# ==========================================
# Enter Stock Symbol
# ==========================================
stock = input("Enter Stock Symbol (Example: TCS.NS): ").upper()

# ==========================================
# Read Dataset
# ==========================================
df = pd.read_csv(f"data/{stock}.csv")

# ==========================================
# Features
# ==========================================
X = df[["Open", "High", "Low", "Volume"]]

# ==========================================
# Target
# ==========================================
y = df["Close"]

# ==========================================
# Train-Test Split
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================================
# Train Model
# ==========================================
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ==========================================
# Create models folder
# ==========================================
os.makedirs("models", exist_ok=True)

# ==========================================
# Save Model
# ==========================================
model_path = f"models/{stock}_rf.pkl"

joblib.dump(model, model_path)

print("\n✅ Model Saved Successfully!")
print("Saved As:", model_path)