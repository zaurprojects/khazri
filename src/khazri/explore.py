# 1. Imports: what do I need for API calls, JSON, and file paths?
import json
from pathlib import Path

import requests

# 2. My spot: a name and its coordinates (from Google Maps)
spot_name = "boulevard"
# 40°22'05.2"N 49°50'36.6"E - this is the spot - 40.3681, 49.8435
latitude = 40.3681
longitude = 49.8435

# 3. WEATHER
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

weather_response = requests.get(weather_url, params=weather_params, timeout=30)

print(weather_response.status_code)
weather_response.raise_for_status()

weather_data = weather_response.json()

raw_dir = Path("data") / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

weather_file = raw_dir / f"weather_{spot_name}.json"
with weather_file.open("w", encoding="utf-8") as f:
    json.dump(weather_data, f, indent=2, ensure_ascii=False)

print(f"Saved {weather_file}") 

# 4. AIR QUALITY: same steps, different URL and params


# 5. Explore:

print(weather_data["latitude"], weather_data["longitude"]) 
print(weather_data["hourly"].keys())
print(len(weather_data["hourly"]["time"]))
print(weather_data["hourly"]["time"][0])
print(weather_data["hourly"]["temperature_2m"][0])