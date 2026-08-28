import yfinance as yf
import os

stocks = [
    "INFY.NS",
    "IRFC.NS",
    "RELIANCE.NS",
    "SBIN.NS"
]

os.makedirs("data", exist_ok=True)

for stock in stocks:
    print(f"Downloading {stock}...")

    df = yf.download(
        stock,
        period="max",
        auto_adjust=False,
        progress=False
    )

    df.to_csv(f"data/{stock}.csv")

    print(f"Saved -> data/{stock}.csv")

print("\nAll datasets updated successfully!")