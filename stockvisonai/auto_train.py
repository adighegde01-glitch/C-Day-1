import os
import joblib
import yfinance as yf
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


# ==========================================
# STOCKS
# Add more stocks here whenever needed
# ==========================================

stocks = [
    "TCS.NS",
    "INFY.NS",
    "IRFC.NS",
    "RELIANCE.NS",
    "SBIN.NS"
]


# ==========================================
# CREATE FOLDERS
# ==========================================

os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)


print("=" * 50)
print("        STOCKVISION AI AUTO TRAINER")
print("=" * 50)


# ==========================================
# LOOP THROUGH ALL STOCKS
# ==========================================

for stock in stocks:

    print("\n")
    print("=" * 50)
    print(f"Processing: {stock}")
    print("=" * 50)

    try:

        # ==================================
        # 1. DOWNLOAD LATEST DATA
        # ==================================

        print("Downloading latest data...")

        df = yf.download(
            stock,
            start="2020-01-01",
            auto_adjust=False,
            progress=False
        )

        if df.empty:
            print(f"❌ No data found for {stock}")
            continue


        # ==================================
        # FIX YFINANCE MULTIINDEX
        # ==================================

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)


        # ==================================
        # REMOVE EMPTY ROWS
        # ==================================

        df = df.dropna()


        # ==================================
        # SAVE DATA
        # ==================================

        df.to_csv(f"data/{stock}.csv")

        print(f"✅ Data updated: {df.index[-1].date()}")


        # ==================================
        # FEATURES AND TARGET
        # ==================================

        X = df[
            [
                "Open",
                "High",
                "Low",
                "Volume"
            ]
        ]

        y = df["Close"]


        # ==================================
        # TRAIN / TEST SPLIT
        # ==================================

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42
        )


        # ==================================
        # 2. LINEAR REGRESSION
        # ==================================

        print("Training Linear Regression...")

        linear_model = LinearRegression()

        linear_model.fit(
            X_train,
            y_train
        )

        linear_predictions = linear_model.predict(X_test)

        linear_mae = mean_absolute_error(
            y_test,
            linear_predictions
        )


        # ==================================
        # 3. RANDOM FOREST
        # ==================================

        print("Training Random Forest...")

        rf_model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        )

        rf_model.fit(
            X_train,
            y_train
        )

        rf_predictions = rf_model.predict(X_test)

        rf_mae = mean_absolute_error(
            y_test,
            rf_predictions
        )


        # ==================================
        # 4. SAVE BOTH MODELS
        # ==================================

        linear_path = f"models/{stock}_linear.pkl"
        rf_path = f"models/{stock}_rf.pkl"

        joblib.dump(
            linear_model,
            linear_path
        )

        joblib.dump(
            rf_model,
            rf_path
        )


        # ==================================
        # 5. FIND BEST MODEL
        # ==================================

        if linear_mae < rf_mae:

            best_model = "linear"

            best_mae = linear_mae

        else:

            best_model = "rf"

            best_mae = rf_mae


        # ==================================
        # SAVE BEST MODEL INFORMATION
        # ==================================

        model_info = {

            "stock": stock,

            "best_model": best_model,

            "linear_mae": linear_mae,

            "rf_mae": rf_mae,

            "best_mae": best_mae,

            "last_data_date": str(
                df.index[-1].date()
            )
        }


        joblib.dump(
            model_info,
            f"models/{stock}_info.pkl"
        )


        # ==================================
        # RESULTS
        # ==================================

        print("\nMODEL COMPARISON")

        print(
            f"Linear Regression MAE : ₹{linear_mae:.2f}"
        )

        print(
            f"Random Forest MAE     : ₹{rf_mae:.2f}"
        )


        if best_model == "linear":

            print(
                "🏆 Best Model: Linear Regression"
            )

        else:

            print(
                "🏆 Best Model: Random Forest"
            )


        print(
            f"✅ Models saved for {stock}"
        )


    except Exception as e:

        print(
            f"❌ Error processing {stock}: {e}"
        )


print("\n")
print("=" * 50)
print("     ALL STOCKS COMPLETED")
print("=" * 50)