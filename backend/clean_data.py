import pandas as pd
import json
import os

os.makedirs("output", exist_ok=True)

df = pd.read_csv("raw_weather.csv")
df["date"] = pd.to_datetime(df["date"])

# Feature creation
df["avg_temp"] = (df["temp_max"] + df["temp_min"]) / 2
df["year"] = df["date"].dt.year

# Save clean dataset for ML
df.to_csv("clean_weather.csv", index=False)

# Aggregate yearly summary for dashboard
summary = (
    df.groupby("year")
      .agg(avg_temp=("avg_temp", "mean"))
      .reset_index()
      .round(2)
)

summary.to_json(
    "output/weather_summary.json",
    orient="records",
    indent=2
)

print("Clean data and yearly summary generated.")
