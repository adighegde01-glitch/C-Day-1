# ==========================================
# StockVision AI
# Streamlit Web App
# ==========================================

import streamlit as st
import pandas as pd
import joblib
import os

# ------------------------------------------
# Page Configuration
# ------------------------------------------

st.set_page_config(
    page_title="StockVision AI",
    page_icon="📈",
    layout="centered"
)

st.title("📈 StockVision AI")
st.subheader("AI Powered Stock Price Prediction")

# ------------------------------------------
# User Inputs
# ------------------------------------------

stock = st.text_input(
    "Stock Symbol",
    placeholder="Example: INFY.NS"
).upper()

open_price = st.number_input(
    "Open Price",
    min_value=0.0,
    format="%.2f"
)

high_price = st.number_input(
    "High Price",
    min_value=0.0,
    format="%.2f"
)

low_price = st.number_input(
    "Low Price",
    min_value=0.0,
    format="%.2f"
)

volume = st.number_input(
    "Volume",
    min_value=0,
    step=1
)

# ------------------------------------------
# Prediction Button
# ------------------------------------------

if st.button("Predict Stock Price"):

    if stock == "":
        st.error("Please enter a Stock Symbol.")
        st.stop()

    linear_model_path = f"models/{stock}_linear.pkl"
    rf_model_path = f"models/{stock}_rf.pkl"

    if not os.path.exists(linear_model_path):
        st.error("Linear Regression model not found.")
        st.stop()

    if not os.path.exists(rf_model_path):
        st.error("Random Forest model not found.")
        st.stop()

    # Load Models
    linear_model = joblib.load(linear_model_path)
    rf_model = joblib.load(rf_model_path)

    # Create Input Data
    new_data = pd.DataFrame({
        "Open": [open_price],
        "High": [high_price],
        "Low": [low_price],
        "Volume": [volume]
    })

    # Predictions
    linear_prediction = linear_model.predict(new_data)[0]
    rf_prediction = rf_model.predict(new_data)[0]

    # ------------------------------------------
    # Choose Best Prediction
    # ------------------------------------------

    difference = abs(linear_prediction - rf_prediction)

    if difference < 2:
        final_prediction = (linear_prediction + rf_prediction) / 2
        model_used = "Linear Regression + Random Forest"
    else:
        final_prediction = rf_prediction
        model_used = "Random Forest"

    # ------------------------------------------
    # Display Result
    # ------------------------------------------

    st.success("Prediction Completed Successfully!")

    st.metric(
        label="Predicted Close Price",
        value=f"₹ {final_prediction:.2f}"
    )

    st.info(f"Model Used : {model_used}")