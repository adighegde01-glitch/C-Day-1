import joblib

stock = input("Enter Stock Symbol (Example: TCS.NS): ").upper()

model = joblib.load(f"models/{stock}_rf.pkl")

print("\n✅ Model Loaded Successfully!")
print(f"Loaded: models/{stock}_rf.pkl")