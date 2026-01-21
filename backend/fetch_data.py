import requests
import pandas as pd

URL = (
    "https://archive-api.open-meteo.com/v1/archive?"
    "latitude=42.6334&longitude=-71.3162"
    "&start_date=2018-01-01&end_date=2023-12-31"
    "&daily=temperature_2m_max,temperature_2m_min"
    "&timezone=auto"
)

def fetch_weather():
    response = requests.get(URL)
    response.raise_for_status()
    data = response.json()

    df = pd.DataFrame({
        "date": data["daily"]["time"],
        "temp_max": data["daily"]["temperature_2m_max"],
        "temp_min": data["daily"]["temperature_2m_min"]
    })

    df.to_csv("raw_weather.csv", index=False)
    print(f"Saved {len(df)} rows to raw_weather.csv")

if __name__ == "__main__":
    fetch_weather()
