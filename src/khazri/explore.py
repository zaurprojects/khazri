# 1. IMPORTS: what do I need for API calls, JSON, and file paths?
import json
from pathlib import Path
from datetime import datetime, timezone

import requests

# 2. SPOT: a name and its coordinates (from Google Maps)
RAW_DIR = Path("data") / "raw"

spot_name = "baku_boulevard"
latitude = 40.3681
longitude = 49.8435


# 3. FUNCTIONS
def fetch(url, params):
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data


def save_raw(data, kind, spot, slot):
    slot_dir = RAW_DIR / f"slot={slot}"
    slot_dir.mkdir(parents=True, exist_ok=True)

    path = slot_dir / f"{kind}_{spot}.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Saved {path}")
    return path


def current_slot():
    current_time = datetime.now(timezone.utc)
    slot_hour = current_time.hour // 6 * 6
    day = current_time.strftime("%Y-%m-%d")
    return f"{day}T{slot_hour:02d}"


# 4. WEATHER:
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": "temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,precipitation",
    "timezone": "GMT",
    "forecast_days": 7,
}

slot = current_slot()
weather_data = fetch(weather_url, weather_params)
save_raw(weather_data, "weather", spot_name, slot)

# 5. AIR QUALITY: same steps, different URL and params
air_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
air_params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": "pm2_5,pm10,dust,us_aqi",
    "timezone": "GMT",
    "forecast_days": 5,
}

air_data = fetch(air_url, air_params)
save_raw(air_data, "air", spot_name, slot)

# 6. EXPLORE:
#print(weather_data["latitude"], weather_data["longitude"])
#print(weather_data["hourly"].keys())
#print(len(weather_data["hourly"]["time"]))
#print(weather_data["hourly"]["time"][0])
#print(weather_data["hourly"]["temperature_2m"][0])

#print(air_data["latitude"], air_data["longitude"])
#print(len(air_data["hourly"]["time"]))
#print(air_data["hourly"]["pm2_5"][0])
#print(air_data["hourly"]["pm2_5"][:24])