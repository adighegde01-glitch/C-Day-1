# ==========================================
# StockVision AI
# utils.py
# ==========================================

import os
import joblib
import numpy as np
import pandas as pd
import yfinance as yf

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Feature columns used consistently for training AND prediction
FEATURE_COLUMNS = ["Open", "High", "Low", "Volume"]


# ==========================================
# Download Latest Stock Data
# ==========================================

def download_stock(stock):

    stock = stock.upper().strip()

    if not stock.endswith(".NS"):
        stock += ".NS"

    os.makedirs("data", exist_ok=True)

    print("Downloading latest data...")

    df = yf.download(
        stock,
        period="10y",
        auto_adjust=False,
        progress=False
    )

    if df.empty:
        return None, None

    # Fix MultiIndex
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    # Keep required columns
    df = df[
        [
            "Date",
            "Open",
            "High",
            "Low",
            "Close",
            "Volume"
        ]
    ]

    df = df.dropna()

    df.to_csv(
        f"data/{stock}.csv",
        index=False
    )

    return stock, df


# ==========================================
# Train Both Models
# ==========================================

def train_models(df):

    X = df[FEATURE_COLUMNS]

    y = df["Close"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    # ------------------------
    # Linear Regression
    # ------------------------

    linear_model = LinearRegression()

    linear_model.fit(
        X_train,
        y_train
    )

    linear_prediction = linear_model.predict(
        X_test
    )

    linear_mae = mean_absolute_error(
        y_test,
        linear_prediction
    )

    linear_r2 = r2_score(
        y_test,
        linear_prediction
    )

    # ------------------------
    # Random Forest
    # ------------------------

    rf_model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    rf_model.fit(
        X_train,
        y_train
    )

    rf_prediction = rf_model.predict(
        X_test
    )

    rf_mae = mean_absolute_error(
        y_test,
        rf_prediction
    )

    rf_r2 = r2_score(
        y_test,
        rf_prediction
    )

    return (
        linear_model,
        rf_model,
        linear_mae,
        rf_mae,
        linear_r2,
        rf_r2
    )


# ==========================================
# Technical Indicators (for charting)
# ==========================================

def add_technical_indicators(df):
    """
    Adds SMA20, SMA50, and RSI14 columns to a price dataframe.
    Expects a 'Close' column. Returns a new dataframe (does not mutate input).
    """

    out = df.copy()

    out["SMA20"] = out["Close"].rolling(window=20, min_periods=1).mean()
    out["SMA50"] = out["Close"].rolling(window=50, min_periods=1).mean()

    delta = out["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=14, min_periods=1).mean()
    avg_loss = loss.rolling(window=14, min_periods=1).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)

    out["RSI14"] = 100 - (100 / (1 + rs))
    out["RSI14"] = out["RSI14"].fillna(50)

    return out
