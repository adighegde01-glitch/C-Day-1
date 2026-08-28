# ==========================================
# StockVision AI - Day 5
# Linear Regression Model (Multi-Stock)
# ==========================================

# Import Libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

# ==========================================
# Enter Stock Symbol
# ==========================================
stock = input("Enter Stock Symbol (Example: TCS.NS): ").upper()

# ==========================================
# Read Dataset
# ==========================================
df = pd.read_csv(f"data/{stock}.csv")

print("\n========== DATASET LOADED ==========\n")
print(df.head())

# ==========================================
# Features (Input)
# ==========================================
X = df[["Open", "High", "Low", "Volume"]]

# ==========================================
# Target (Output)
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

print("\n========== DATA SPLIT ==========")
print("Training Data :", X_train.shape)
print("Testing Data  :", X_test.shape)

# ==========================================
# Create Linear Regression Model
# ==========================================
model = LinearRegression()

# ==========================================
# Train Model
# ==========================================
model.fit(X_train, y_train)

print("\n✅ Model Trained Successfully!")

# ==========================================
# Predict Stock Prices
# ==========================================
predictions = model.predict(X_test)

print("\n========== FIRST 10 PREDICTIONS ==========")

result = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": predictions
})

print(result.head(10))

# ==========================================
# Evaluate Model
# ==========================================
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\n========== MODEL PERFORMANCE ==========")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("R² Score:", round(r2, 4))

# ==========================================
# Save Model
# ==========================================
os.makedirs("models", exist_ok=True)

model_path = f"models/{stock}_linear.pkl"

joblib.dump(model, model_path)

print(f"\n✅ Model saved successfully as:\n{model_path}")