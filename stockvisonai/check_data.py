import pandas as pd

df = pd.read_csv("data/SBIN.NS.csv")

print("\n========== LAST 10 ROWS ==========\n")
print(df.tail(10))

print("\n========== CLOSE PRICE RANGE ==========\n")
print("Minimum Close :", df["Close"].min())
print("Maximum Close :", df["Close"].max())