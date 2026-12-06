# 1. IMPORTS: what do I need for API calls, JSON, and file paths?
import json
from pathlib import Path

import requests

# 2. SPOT: a name and its coordinates (from Google Maps)
RAW_DIR = Path("data") / "raw"

spot_name = "baku_boulevard"
latitude = 40.3681
longitude = 49.8435

def fetch(url, params):
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data

def save_raw(data, kind, spot):
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    path = RAW_DIR / f"{kind}_{spot}.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Saved {path}")
    return path

# 3. WEATHER:
#    a. The endpoint URL
#    b. A params dict: latitude, longitude, hourly, timezone, forecast_days
#    c. Send the GET request (don't forget the timeout)
#    d. Print the status code, then stop loudly if it isn't OK
#    e. Turn the response into a Python dict
#    f. Print the top-level keys
#    g. Save it to data/raw/weather_<spot>.json (create the folder if missing)
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": "temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,precipitation",
    "timezone": "GMT",
    "forecast_days": 7,
}

weather_data = fetch(weather_url, weather_params)
save_raw(weather_data, "weather", spot_name)

# 4. AIR QUALITY: same steps, different URL and params
air_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
air_params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": "pm2_5,pm10,dust,us_aqi",
    "timezone": "GMT",
    "forecast_days": 5,
}

air_data = fetch(air_url, air_params)
save_raw(air_data, "air", spot_name)

# 5. EXPLORE:
#print(weather_data["latitude"], weather_data["longitude"])
#print(weather_data["hourly"].keys())
#print(len(weather_data["hourly"]["time"]))
#print(weather_data["hourly"]["time"][0])
#print(weather_data["hourly"]["temperature_2m"][0])

#print(air_data["latitude"], air_data["longitude"])
#print(len(air_data["hourly"]["time"]))
#print(air_data["hourly"]["pm2_5"][0])
#print(air_data["hourly"]["pm2_5"][:24])