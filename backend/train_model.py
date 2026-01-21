import pandas as pd
import json
import os
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

os.makedirs("output", exist_ok=True)

df = pd.read_csv("clean_weather.csv")
df["date"] = pd.to_datetime(df["date"])

# Feature engineering
df["rolling_7"] = df["avg_temp"].rolling(7).mean()
df["rolling_14"] = df["avg_temp"].rolling(14).mean()
df["month"] = df["date"].dt.month
df["day_of_year"] = df["date"].dt.dayofyear

# Target: next-day average temperature
df["target"] = df["avg_temp"].shift(-1)
df = df.dropna()

features = ["rolling_7", "rolling_14", "month", "day_of_year"]
X = df[features]
y = df["target"]

# Time-based split
split_idx = int(len(df) * 0.8)
X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

model = LinearRegression()
model.fit(X_train, y_train)

preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)

output = {
    "mae": round(mae, 2),
    "latest_prediction": round(preds[-1], 2)
}

with open("output/predictions.json", "w") as f:
    json.dump(output, f, indent=2)

print("Model trained.")
print(f"MAE: {output['mae']}")
print(f"Next-day prediction: {output['latest_prediction']}")
