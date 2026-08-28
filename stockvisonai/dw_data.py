import yfinance as yf
import os

# Ask user for stock symbol
symbol = input("Enter Stock Symbol (Example: TCS.NS, INFY.NS, IRFC.NS): ").upper()

print(f"\nDownloading {symbol} stock data...")

# Download stock data
stock = yf.download(
    symbol,
    start="2020-01-01",
    end="2025-01-01",
    auto_adjust=False
)

# Flatten MultiIndex columns if needed
if hasattr(stock.columns, "levels"):
    stock.columns = stock.columns.get_level_values(0)

# Check if data was downloaded
if stock.empty:
    print("❌ Invalid stock symbol or no data found.")
else:
    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Save CSV
    filename = f"data/{symbol}.csv"
    stock.to_csv(filename)

    print("\nFirst 5 Rows:")
    print(stock.head())

    print("\nShape of Dataset:")
    print(stock.shape)

    print(f"\n✅ Data saved successfully as {filename}")