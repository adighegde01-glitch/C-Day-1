import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import joblib
import os
import plotly.graph_objects as go

from utils import train_models, add_technical_indicators
from company_lookup import get_symbol


# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="StockVision AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM THEME / CSS
# =========================================================

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

/* ---------- App background ---------- */
.stApp {
    background: radial-gradient(circle at 10% 0%, #131b2e 0%, #0b0f19 45%, #090c14 100%);
    color: #E6E8F0;
}

/* Hide default streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {background: transparent !important;}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f1526 0%, #0a0e19 100%);
    border-right: 1px solid rgba(255,255,255,0.06);
}
section[data-testid="stSidebar"] * {
    color: #E6E8F0;
}

/* ---------- Headings ---------- */
h1, h2, h3 {
    font-family: 'Poppins', sans-serif;
    letter-spacing: -0.02em;
}

/* ---------- Hero banner ---------- */
.sv-hero {
    padding: 26px 32px;
    border-radius: 18px;
    background: linear-gradient(120deg, #0f6d63 0%, #1b3a8c 55%, #5b2a86 100%);
    box-shadow: 0 10px 40px rgba(27, 58, 140, 0.35);
    margin-bottom: 22px;
    position: relative;
    overflow: hidden;
}
.sv-hero h1 {
    color: #ffffff;
    font-size: 2.1rem;
    margin: 0 0 4px 0;
    font-weight: 800;
}
.sv-hero p {
    color: rgba(255,255,255,0.85);
    margin: 0;
    font-size: 1.02rem;
}
.sv-badge-row {
    margin-top: 14px;
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}
.sv-badge {
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.22);
    color: #fff;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    backdrop-filter: blur(4px);
}

/* ---------- Section card (native bordered container) ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 16px !important;
    margin-bottom: 18px;
}
div[data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 4px 4px;
}
.sv-card h3, .sv-card h4 {
    margin-top: 0;
}

/* ---------- Constrain overall width for a cleaner, centered layout ---------- */
.block-container {
    max-width: 1180px;
    padding-top: 1.6rem;
    padding-bottom: 3rem;
}

/* ---------- Radio groups as pill nav / segmented toggle ---------- */
div[role="radiogroup"] label {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 10px;
    padding: 8px 14px !important;
    margin: 0 6px 6px 0 !important;
    transition: background 0.15s ease, border 0.15s ease;
    cursor: pointer;
}
div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.07);
}
div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(120deg, rgba(52,211,192,0.20), rgba(124,140,255,0.20));
    border: 1px solid rgba(52,211,192,0.5);
}
div[data-baseweb="radio"] > div:first-child {
    display: none !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    display: block;
    width: 100%;
}

/* ---------- Signal badge ---------- */
.sv-signal {
    display: inline-block;
    padding: 10px 22px;
    border-radius: 12px;
    font-weight: 800;
    font-size: 1.1rem;
    letter-spacing: 0.02em;
}
.sv-signal-buy { background: rgba(34, 197, 94, 0.15); color: #4ade80; border: 1px solid rgba(74,222,128,0.4); }
.sv-signal-sell { background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(248,113,113,0.4); }
.sv-signal-hold { background: rgba(234, 179, 8, 0.15); color: #facc15; border: 1px solid rgba(250,204,21,0.4); }

/* ---------- Prediction hero card ---------- */
.sv-pred-card {
    background: linear-gradient(135deg, rgba(27,58,140,0.35), rgba(91,42,134,0.25));
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 16px;
    padding: 22px 24px;
}
.sv-pred-label {
    font-size: 0.85rem;
    color: rgba(255,255,255,0.65);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 600;
}
.sv-pred-value {
    font-size: 2.3rem;
    font-weight: 800;
    color: #ffffff;
    margin: 2px 0 8px 0;
    font-family: 'Poppins', sans-serif;
}

/* ---------- Metric override ---------- */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    padding: 14px 16px 10px 16px;
}
div[data-testid="stMetricLabel"] {
    color: rgba(230,232,240,0.65) !important;
}
div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-family: 'Poppins', sans-serif;
    font-size: 1.55rem !important;
    white-space: normal !important;
    overflow-wrap: break-word;
    line-height: 1.25;
}

/* ---------- Buttons ---------- */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    padding: 0.55rem 1.2rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease;
}

/* Primary buttons: solid gradient */
.stButton > button[kind="primary"],
.stButton > button[data-testid="baseButton-primary"] {
    background: linear-gradient(120deg, #0f9d8b, #1b3a8c);
    color: white;
    border: none;
}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="baseButton-primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(15, 157, 139, 0.35);
    color: white;
}

/* Secondary buttons: subtle outline */
.stButton > button[kind="secondary"],
.stButton > button[data-testid="baseButton-secondary"] {
    background: rgba(255,255,255,0.03);
    color: #E6E8F0;
    border: 1px solid rgba(255,255,255,0.10);
}
.stButton > button[kind="secondary"]:hover,
.stButton > button[data-testid="baseButton-secondary"]:hover {
    background: rgba(255,255,255,0.08);
    border-color: rgba(255,255,255,0.2);
    color: #ffffff;
}

/* ---------- Sidebar nav buttons ---------- */
section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    justify-content: flex-start;
    text-align: left;
    margin-bottom: 6px;
    font-size: 0.95rem;
}

/* ---------- Inputs ---------- */
.stTextInput input, .stNumberInput input {
    background: rgba(255,255,255,0.04) !important;
    color: #E6E8F0 !important;
    border-radius: 10px !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
}

/* ---------- Tables ---------- */
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
}

/* ---------- Select boxes ---------- */
div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.04) !important;
    border-radius: 10px !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
}

/* ---------- Divider ---------- */
hr {
    border-color: rgba(255,255,255,0.08) !important;
}

/* ---------- Caption / muted text ---------- */
.sv-muted {
    color: rgba(230,232,240,0.55);
    font-size: 0.85rem;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

if "prediction_cache" not in st.session_state:
    st.session_state.prediction_cache = {}

if "watchlist" not in st.session_state:
    st.session_state.watchlist = []


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def normalize_stock_symbol(value):

    symbol = str(value).strip().upper()

    if symbol.endswith(".IN"):
        symbol = symbol[:-3] + ".NS"

    if symbol and not symbol.endswith(".NS"):
        symbol += ".NS"

    return symbol


@st.cache_data(ttl=300, show_spinner=False)
def download_stock_data(symbol, period="2y"):

    data = yf.download(
        symbol,
        period=period,
        progress=False,
        auto_adjust=False
    )

    if data.empty:
        return pd.DataFrame()

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data.reset_index(inplace=True)

    required_columns = ["Open", "High", "Low", "Close", "Volume"]
    missing = [col for col in required_columns if col not in data.columns]

    if missing:
        return pd.DataFrame()

    return data


def get_prediction_for_stock(symbol):

    try:

        df = download_stock_data(symbol)

        if df.empty:
            return None

        os.makedirs("data", exist_ok=True)
        os.makedirs("models", exist_ok=True)

        df.to_csv(f"data/{symbol}.csv", index=False)

        linear_model_path = f"models/{symbol}_linear.pkl"
        rf_model_path = f"models/{symbol}_rf.pkl"

        if os.path.exists(linear_model_path) and os.path.exists(rf_model_path):

            linear_model = joblib.load(linear_model_path)
            rf_model = joblib.load(rf_model_path)

            linear_r2 = None
            rf_r2 = None

        else:

            with st.spinner("🤖 Training AI models for the first time on this stock..."):

                (
                    linear_model,
                    rf_model,
                    linear_mae,
                    rf_mae,
                    linear_r2,
                    rf_r2
                ) = train_models(df)

                joblib.dump(linear_model, linear_model_path)
                joblib.dump(rf_model, rf_model_path)

        latest = df.iloc[-1]

        open_price = float(latest["Open"])
        high_price = float(latest["High"])
        low_price = float(latest["Low"])
        close_price = float(latest["Close"])
        volume = int(latest["Volume"])

        input_df = pd.DataFrame({
            "Open": [open_price],
            "High": [high_price],
            "Low": [low_price],
            "Volume": [volume]
        })

        linear_pred = float(linear_model.predict(input_df)[0])
        rf_pred = float(rf_model.predict(input_df)[0])

        if linear_r2 is not None and rf_r2 is not None and linear_r2 > rf_r2:
            prediction = linear_pred
            model_used = "Linear Regression"
            accuracy = linear_r2
        else:
            prediction = rf_pred
            model_used = "Random Forest"
            accuracy = rf_r2

        change = ((prediction - close_price) / close_price) * 100

        if change >= 2:
            signal = "STRONG BUY"
        elif change >= 0.5:
            signal = "BUY"
        elif change <= -2:
            signal = "STRONG SELL"
        elif change <= -0.5:
            signal = "SELL"
        else:
            signal = "HOLD"

        result = {
            "df": df,
            "open": open_price,
            "high": high_price,
            "low": low_price,
            "close": close_price,
            "volume": volume,
            "prediction": prediction,
            "linear_pred": linear_pred,
            "rf_pred": rf_pred,
            "linear_r2": linear_r2,
            "rf_r2": rf_r2,
            "model_used": model_used,
            "accuracy": accuracy,
            "change": change,
            "signal": signal
        }

        st.session_state.prediction_cache[symbol] = result

        return result

    except Exception as error:
        st.error(f"Unable to process {symbol}: {error}")
        return None


def get_current_price(symbol):
    try:
        df = download_stock_data(symbol)
        if df.empty:
            return None
        return float(df.iloc[-1]["Close"])
    except Exception:
        return None


def get_quote(symbol):
    """Returns (current_price, previous_close, pct_change) or (None, None, None)."""
    try:
        df = download_stock_data(symbol, period="1mo")
        if df.empty or len(df) < 2:
            return None, None, None
        current = float(df.iloc[-1]["Close"])
        previous = float(df.iloc[-2]["Close"])
        pct = ((current - previous) / previous) * 100
        return current, previous, pct
    except Exception:
        return None, None, None


def signal_class(signal):
    if "BUY" in signal:
        return "sv-signal sv-signal-buy"
    if "SELL" in signal:
        return "sv-signal sv-signal-sell"
    return "sv-signal sv-signal-hold"


def format_compact_number(value):
    """Abbreviates large numbers so they fit in a metric card, e.g. 6,870,933 -> 6.87M."""
    n = float(value)
    sign = "-" if n < 0 else ""
    n = abs(n)

    if n >= 1_000_000_000:
        return f"{sign}{n/1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"{sign}{n/1_000_000:.2f}M"
    if n >= 1_000:
        return f"{sign}{n/1_000:.1f}K"
    return f"{sign}{n:,.0f}"


def render_candlestick(df, symbol_label):

    chart_df = add_technical_indicators(df)

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=chart_df["Date"],
        open=chart_df["Open"],
        high=chart_df["High"],
        low=chart_df["Low"],
        close=chart_df["Close"],
        name=symbol_label,
        increasing_line_color="#4ade80",
        decreasing_line_color="#f87171"
    ))

    fig.add_trace(go.Scatter(
        x=chart_df["Date"], y=chart_df["SMA20"],
        line=dict(color="#38bdf8", width=1.4),
        name="SMA 20"
    ))

    fig.add_trace(go.Scatter(
        x=chart_df["Date"], y=chart_df["SMA50"],
        line=dict(color="#facc15", width=1.4),
        name="SMA 50"
    ))

    fig.update_layout(
        height=440,
        margin=dict(l=10, r=10, t=30, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E6E8F0"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)", rangeslider=dict(visible=False)),
        yaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
    )

    st.plotly_chart(fig, use_container_width=True)

    # RSI mini chart
    rsi_fig = go.Figure()

    rsi_fig.add_trace(go.Scatter(
        x=chart_df["Date"], y=chart_df["RSI14"],
        line=dict(color="#a78bfa", width=1.6),
        name="RSI (14)"
    ))

    rsi_fig.add_hline(y=70, line_dash="dot", line_color="rgba(248,113,113,0.6)")
    rsi_fig.add_hline(y=30, line_dash="dot", line_color="rgba(74,222,128,0.6)")

    rsi_fig.update_layout(
        height=160,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E6E8F0"),
        showlegend=False,
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.06)", range=[0, 100]),
    )

    st.plotly_chart(rsi_fig, use_container_width=True)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding: 6px 0 14px 0;">
            <div style="font-family:'Poppins',sans-serif; font-weight:800; font-size:1.5rem;
                        background: linear-gradient(120deg, #34d3c0, #7c8cff);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                📈 StockVision AI
            </div>
            <div style="font-size:0.78rem; color: rgba(230,232,240,0.55); margin-top:2px;">
                AI-Powered NSE Market Intelligence
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    if "nav" not in st.session_state:
        st.session_state.nav = "🔮 Predict & Analyze"

    nav_options = [
        "🔮 Predict & Analyze",
        "👁️ Watchlist",
        "💼 My Portfolio",
        "ℹ️ About"
    ]

    for option in nav_options:
        is_active = st.session_state.nav == option
        if st.button(
            option,
            key=f"nav_btn_{option}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):
            st.session_state.nav = option
            st.rerun()

    nav = st.session_state.nav

    st.divider()

    st.markdown("**📊 Market Snapshot**")

    market_indices = [
        ("^NSEI", "NIFTY 50"),
        ("^BSESN", "SENSEX"),
        ("^NSEBANK", "NIFTY BANK"),
        ("BSE-BANK.BO", "BANKEX"),
        ("^CNXIT", "NIFTY IT"),
    ]

    for index_symbol, index_label in market_indices:
        price, prev, pct = get_quote(index_symbol)
        if price is not None:
            arrow = "▲" if pct >= 0 else "▼"
            color = "#4ade80" if pct >= 0 else "#f87171"
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; padding:4px 0; font-size:0.85rem;">
                    <span>{index_label}</span>
                    <span style="color:{color}; font-weight:600;">
                        {price:,.2f} {arrow} {pct:+.2f}%
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.caption(f"{index_label}: unavailable")

    st.divider()

    st.caption("Developed by Aditya Hegde")
    st.caption("Models: Linear Regression · Random Forest")


# =========================================================
# HERO BANNER
# =========================================================

st.markdown(
    """
    <div class="sv-hero">
        <h1>📈 StockVision AI</h1>
        <p>Live NSE data, machine-learning price forecasts, and portfolio analytics — all in one place.</p>
        <div class="sv-badge-row">
            <span class="sv-badge">🤖 Dual-Model AI</span>
            <span class="sv-badge">📡 Live Yahoo Finance Data</span>
            <span class="sv-badge">💼 Portfolio Tracking</span>
            <span class="sv-badge">📉 Technical Indicators</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# PREDICT & ANALYZE
# =========================================================

if nav == "🔮 Predict & Analyze":

    with st.container(border=True):

        st.markdown("#### 🔍 Choose a Stock")

        search_mode = st.radio(
            "Search by",
            ["NSE Symbol", "Company Name"],
            horizontal=True,
            label_visibility="collapsed"
        )

        stock = None

        if search_mode == "NSE Symbol":

            stock_input = st.text_input(
                "Enter NSE Stock Symbol",
                placeholder="Example: SBIN, INFY, RELIANCE",
                key="prediction_stock_input"
            )

            if stock_input.strip():
                stock = normalize_stock_symbol(stock_input)

        else:

            company_input = st.text_input(
                "Enter Company Name",
                placeholder="Example: State Bank of India, Infosys, Tata Motors",
                key="prediction_company_input"
            )

            if company_input.strip():
                with st.spinner("Looking up NSE symbol..."):
                    resolved = get_symbol(company_input)

                if resolved:
                    stock = resolved
                    st.caption(f"✅ Resolved to symbol: **{stock}**")
                else:
                    st.warning("Could not resolve a matching NSE symbol. Try the exact NSE symbol instead.")

        predict_clicked = st.button("🔮 Predict Stock", type="primary")

    if predict_clicked:

        if not stock:
            st.warning("Please enter a stock symbol or company name.")
            st.stop()

        with st.spinner("Downloading latest data and running AI models..."):
            result = get_prediction_for_stock(stock)

        if result is not None:
            # Remember which stock's results to keep showing, even after the
            # page reruns from clicking "Add to My Portfolio" further below.
            st.session_state.last_predicted_stock = stock
        else:
            st.error(f"❌ Could not fetch data/predict for '{stock}'. Please check the symbol and try again.")

    # Render the results for the most recently predicted stock (if any),
    # regardless of whether this rerun was triggered by the Predict button
    # or by a button inside this results block (e.g. Add to My Portfolio).
    if stock and st.session_state.get("last_predicted_stock") == stock and stock in st.session_state.prediction_cache:

            result = st.session_state.prediction_cache[stock]

            df = result["df"]
            open_price = result["open"]
            high_price = result["high"]
            low_price = result["low"]
            close_price = result["close"]
            volume = result["volume"]
            prediction = result["prediction"]
            model_used = result["model_used"]
            accuracy = result["accuracy"]
            change = result["change"]
            signal = result["signal"]

            label = stock.replace(".NS", "")

            st.success(f"✅ Prediction completed for **{label}**")

            # ---------- CURRENT VALUES ----------
            a, b, c, d, e = st.columns(5)
            a.metric("Open", f"₹ {open_price:,.2f}")
            b.metric("High", f"₹ {high_price:,.2f}")
            c.metric("Low", f"₹ {low_price:,.2f}")
            d.metric("Close", f"₹ {close_price:,.2f}")
            e.metric("Volume", format_compact_number(volume), help=f"{volume:,} shares")

            st.write("")

            # ---------- PREDICTION + SIGNAL ----------
            pred_col, sig_col = st.columns([2, 1])

            with pred_col:
                st.markdown(
                    f"""
                    <div class="sv-pred-card">
                        <div class="sv-pred-label">AI Predicted Closing Price</div>
                        <div class="sv-pred-value">₹ {prediction:,.2f}</div>
                        <div class="sv-muted">Expected change: {change:+.2f}% vs current close · Model: {model_used}
                        {' · Accuracy N/A (cached model)' if accuracy is None else f' · Accuracy (R²): {accuracy*100:.1f}%'}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with sig_col:
                st.markdown(
                    f"""
                    <div class="sv-card" style="text-align:center; height:100%; display:flex;
                                flex-direction:column; justify-content:center;">
                        <div class="sv-muted" style="margin-bottom:8px;">Recommendation</div>
                        <span class="{signal_class(signal)}">{signal}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # ---------- MODEL COMPARISON ----------
            with st.expander("🧠 Model Comparison Details"):
                m1, m2 = st.columns(2)
                with m1:
                    st.markdown("**Linear Regression**")
                    st.write(f"Prediction: ₹ {result['linear_pred']:,.2f}")
                    if result["linear_r2"] is not None:
                        st.write(f"R² Accuracy: {result['linear_r2']*100:.2f}%")
                with m2:
                    st.markdown("**Random Forest**")
                    st.write(f"Prediction: ₹ {result['rf_pred']:,.2f}")
                    if result["rf_r2"] is not None:
                        st.write(f"R² Accuracy: {result['rf_r2']*100:.2f}%")

            st.divider()

            # ---------- CHART ----------
            st.markdown("#### 📉 Price Chart & Technical Indicators")
            render_candlestick(df, label)

            st.divider()

            # ---------- ADD TO PORTFOLIO ----------
            with st.container(border=True):

                st.markdown("#### 💼 Add This Stock to Portfolio")

                p1, p2 = st.columns(2)
                with p1:
                    shares_to_add = st.number_input(
                        "Number of Shares Purchased", min_value=1, value=1, step=1,
                        key=f"prediction_shares_{stock}"
                    )
                with p2:
                    purchase_price = st.number_input(
                        "Purchase Price per Share (₹)", min_value=0.01, value=float(close_price), step=0.01,
                        key=f"prediction_purchase_{stock}"
                    )

                if st.button("➕ Add to My Portfolio", key=f"add_prediction_{stock}"):
                    st.session_state.portfolio.append({
                        "stock": stock,
                        "shares": int(shares_to_add),
                        "buy_price": float(purchase_price)
                    })
                    st.success(f"✅ {int(shares_to_add)} share(s) of {label} added to your portfolio.")

            # ---------- WATCHLIST ----------
            if stock not in st.session_state.watchlist:
                if st.button(f"👁️ Add {label} to Watchlist"):
                    st.session_state.watchlist.append(stock)
                    st.success(f"Added {label} to your watchlist.")

            # ---------- PROFIT CALCULATOR ----------
            with st.container(border=True):

                st.markdown("#### 💰 Expected Profit Calculator")

                investment = st.number_input(
                    "Enter Investment Amount (₹)", min_value=1.0, value=10000.0, step=100.0,
                    key=f"investment_{stock}"
                )

                shares = int(investment // close_price)

                if shares > 0:
                    actual_investment = shares * close_price
                    expected_value = shares * prediction
                    expected_profit = expected_value - actual_investment
                    expected_return = (expected_profit / actual_investment) * 100

                    q1, q2, q3, q4 = st.columns(4)
                    q1.metric("Shares Purchased", f"{shares}")
                    q2.metric("Amount Invested", f"₹ {actual_investment:,.2f}")
                    q3.metric("Expected Value", f"₹ {expected_value:,.2f}")
                    q4.metric("Expected Profit/Loss", f"₹ {expected_profit:,.2f}")
                    st.metric("Expected Return", f"{expected_return:.2f}%")
                else:
                    st.warning("Investment amount is less than the current share price.")

            # ---------- DOWNLOAD ----------
            st.download_button(
                "📥 Download Historical Dataset (CSV)",
                df.to_csv(index=False),
                file_name=f"{stock}.csv",
                mime="text/csv"
            )


# =========================================================
# WATCHLIST
# =========================================================

elif nav == "👁️ Watchlist":

    st.markdown("### 👁️ Watchlist")
    st.caption("Track stocks you're keeping an eye on — no purchase required.")

    with st.container(border=True):
        st.markdown("#### ➕ Add to Watchlist")
        wl_input = st.text_input("Add NSE Symbol", placeholder="Example: TCS, HDFCBANK, WIPRO", key="watchlist_input")
        if st.button("➕ Add to Watchlist"):
            if wl_input.strip():
                symbol = normalize_stock_symbol(wl_input)
                if symbol not in st.session_state.watchlist:
                    st.session_state.watchlist.append(symbol)
                    st.success(f"Added {symbol.replace('.NS','')} to your watchlist.")
                else:
                    st.info("Already in your watchlist.")
            else:
                st.warning("Please enter a symbol.")

    if not st.session_state.watchlist:
        st.info("📭 Your watchlist is empty. Add stocks above or from the Predict page.")
    else:
        rows = []
        for symbol in st.session_state.watchlist:
            price, prev, pct = get_quote(symbol)
            rows.append({
                "Stock": symbol.replace(".NS", ""),
                "Price": f"₹ {price:,.2f}" if price is not None else "N/A",
                "Change": f"{pct:+.2f}%" if pct is not None else "N/A",
            })

        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        remove_choice = st.selectbox(
            "Remove a stock",
            ["Select..."] + [s.replace(".NS", "") for s in st.session_state.watchlist]
        )
        if remove_choice != "Select...":
            if st.button("🗑️ Remove from Watchlist"):
                st.session_state.watchlist = [
                    s for s in st.session_state.watchlist if s.replace(".NS", "") != remove_choice
                ]
                st.rerun()


# =========================================================
# MY PORTFOLIO
# =========================================================

elif nav == "💼 My Portfolio":

    st.markdown("### 💼 My Portfolio")
    st.caption("Add the stocks you've purchased and track value, profit/loss, and AI recommendations.")

    with st.container(border=True):

        st.markdown("#### ➕ Add Stock to Portfolio")

        portfolio_symbol_input = st.text_input(
            "Enter NSE Stock Symbol",
            placeholder="Example: SBIN, INFY, RELIANCE",
            key="portfolio_stock_input"
        )

        portfolio_symbol = normalize_stock_symbol(portfolio_symbol_input)

        c1, c2 = st.columns(2)
        with c1:
            portfolio_shares = st.number_input(
                "Number of Shares Purchased", min_value=1, value=1, step=1, key="portfolio_shares"
            )
        with c2:
            portfolio_buy_price = st.number_input(
                "Purchase Price per Share (₹)", min_value=0.01, value=100.00, step=0.01, key="portfolio_buy_price"
            )

        if st.button("➕ Add to My Portfolio", type="primary", key="portfolio_add_button"):
            if portfolio_symbol_input.strip() == "":
                st.warning("Please enter a stock symbol.")
            else:
                st.session_state.portfolio.append({
                    "stock": portfolio_symbol,
                    "shares": int(portfolio_shares),
                    "buy_price": float(portfolio_buy_price)
                })
                st.success(
                    f"✅ {int(portfolio_shares)} share(s) of {portfolio_symbol.replace('.NS', '')} added."
                )

    st.markdown("#### 📊 Your Holdings")

    if len(st.session_state.portfolio) == 0:
        st.info("📭 No stocks added yet. Use the form above to add your purchased stocks.")
    else:

        portfolio_rows = []

        for item in st.session_state.portfolio:

            symbol = item["stock"]
            shares = int(item["shares"])
            buy_price = float(item["buy_price"])

            current_price = get_current_price(symbol)
            if current_price is None:
                current_price = buy_price

            invested = shares * buy_price
            current_value = shares * current_price
            profit = current_value - invested
            return_pct = (profit / invested) * 100 if invested > 0 else 0.0

            prediction_result = st.session_state.prediction_cache.get(symbol)

            if prediction_result is not None:
                recommendation = prediction_result["signal"]
            else:
                if return_pct >= 5:
                    recommendation = "HOLD / REVIEW"
                elif return_pct <= -5:
                    recommendation = "REVIEW / SELL"
                else:
                    recommendation = "HOLD"

            portfolio_rows.append({
                "Stock": symbol.replace(".NS", ""),
                "Shares": shares,
                "Buy Price": buy_price,
                "Current Price": current_price,
                "Invested": invested,
                "Current Value": current_value,
                "Profit/Loss": profit,
                "Return %": return_pct,
                "Recommendation": recommendation
            })

        portfolio_df = pd.DataFrame(portfolio_rows)

        total_invested = portfolio_df["Invested"].sum()
        total_current_value = portfolio_df["Current Value"].sum()
        total_profit = portfolio_df["Profit/Loss"].sum()
        total_return = (total_profit / total_invested) * 100 if total_invested > 0 else 0.0

        s1, s2, s3, s4 = st.columns(4)
        s1.metric("Total Invested", f"₹ {total_invested:,.2f}")
        s2.metric("Current Value", f"₹ {total_current_value:,.2f}")
        s3.metric("Total Profit/Loss", f"₹ {total_profit:,.2f}", delta=f"{total_return:.2f}%")
        s4.metric("Total Return", f"{total_return:.2f}%")

        st.write("")

        # ---------- VISUALS ----------
        v1, v2 = st.columns(2)

        with v1:
            st.markdown("**Portfolio Allocation**")
            pie_fig = go.Figure(data=[go.Pie(
                labels=portfolio_df["Stock"],
                values=portfolio_df["Current Value"],
                hole=0.55,
                marker=dict(colors=["#34d3c0", "#7c8cff", "#facc15", "#f87171", "#a78bfa", "#4ade80"])
            )])
            pie_fig.update_layout(
                height=320, margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#E6E8F0"),
                legend=dict(orientation="h", yanchor="bottom", y=-0.15)
            )
            st.plotly_chart(pie_fig, use_container_width=True)

        with v2:
            st.markdown("**Profit / Loss by Stock**")
            bar_colors = ["#4ade80" if v >= 0 else "#f87171" for v in portfolio_df["Profit/Loss"]]
            bar_fig = go.Figure(data=[go.Bar(
                x=portfolio_df["Stock"], y=portfolio_df["Profit/Loss"], marker_color=bar_colors
            )])
            bar_fig.update_layout(
                height=320, margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#E6E8F0"),
                xaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.06)"),
            )
            st.plotly_chart(bar_fig, use_container_width=True)

        st.divider()

        # ---------- HOLDINGS TABLE ----------
        display_df = portfolio_df.copy()
        for col in ["Buy Price", "Current Price", "Invested", "Current Value", "Profit/Loss"]:
            display_df[col] = display_df[col].map(lambda x: f"₹ {x:,.2f}")
        display_df["Return %"] = display_df["Return %"].map(lambda x: f"{x:.2f}%")

        st.dataframe(display_df, use_container_width=True, hide_index=True)

        # ---------- REMOVE HOLDINGS ----------
        st.markdown("#### 🗑️ Manage Holdings")

        for index, item in enumerate(st.session_state.portfolio):
            symbol_name = item["stock"].replace(".NS", "")
            delete_col1, delete_col2 = st.columns([5, 1])
            with delete_col1:
                st.write(f"**{symbol_name}** — {item['shares']} shares @ ₹{item['buy_price']:.2f}")
            with delete_col2:
                if st.button("Remove", key=f"remove_{index}"):
                    st.session_state.portfolio.pop(index)
                    st.rerun()


# =========================================================
# ABOUT
# =========================================================

else:

    with st.container(border=True):
        st.markdown("### ℹ️ About StockVision AI")
        st.write(
            "StockVision AI pulls live NSE market data via Yahoo Finance and trains two machine "
            "learning models — Linear Regression and Random Forest — per stock to forecast the "
            "next closing price. It automatically picks whichever model scored a higher R² during "
            "backtesting, and blends that with a simple momentum signal (STRONG BUY → STRONG SELL)."
        )
        st.markdown("**Tech stack:** Streamlit · scikit-learn · yfinance · Plotly · pandas")

    with st.container(border=True):
        st.markdown("### ⚠️ Disclaimer")
        st.write(
            "Predictions are generated by statistical models trained on historical price data and "
            "are provided for educational purposes only. This is **not** financial advice. Markets "
            "are volatile and past performance does not guarantee future results — always do your "
            "own research before investing."
        )


# =========================================================
# FOOTER
# =========================================================

st.divider()
st.caption("Developed by Aditya Hegde | StockVision AI · Data via Yahoo Finance")