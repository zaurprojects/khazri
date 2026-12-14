# IMPORTS
import csv
from datetime import datetime, timezone
import json
import logging
from pathlib import Path
import time

import requests

# SETTINGS
RAW_DIR = Path("data") / "raw"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
LOCATIONS_FILE = Path("locations.csv")

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "collect.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("khazri")


# FUNCTIONS
def load_locations():
    with open(LOCATIONS_FILE, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows


def fetch(url, params):
    for attempt in range(1, 4):
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            return data
        except requests.exceptions.RequestException as error:
            status = error.response.status_code if error.response is not None else None
            if status is not None and 400 <= status < 500 and status != 429:
                raise
            if attempt == 3:
                raise
            log.warning(f"Attempt {attempt} failed, waiting...")
            time.sleep(2**attempt)


def save_raw(data, kind, spot, slot):
    slot_dir = RAW_DIR / f"slot={slot}"
    slot_dir.mkdir(parents=True, exist_ok=True)

    path = slot_dir / f"{kind}_{spot}.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    log.info(f"Saved {path}")
    return path


def current_slot(current_time=None):
    if current_time is None:
        current_time = datetime.now(timezone.utc)
    slot_hour = current_time.hour // 6 * 6
    day = current_time.strftime("%Y-%m-%d")
    return f"{day}T{slot_hour:02d}"


# MAIN RUN
def main():
    locations = load_locations()
    saved_files = []
    slot = current_slot()
    log.info(f"Run started for slot {slot}")

    for spot in locations:
        name = spot["name"]
        lat = float(spot["latitude"])
        lon = float(spot["longitude"])

        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "hourly": "temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,precipitation",
            "timezone": "GMT",
            "forecast_days": 7,
            "past_days": 1,
        }
        weather_data = fetch(WEATHER_URL, weather_params)
        weather_path = save_raw(weather_data, "weather", name, slot)
        saved_files.append(weather_path.name)

        air_params = {
            "latitude": lat,
            "longitude": lon,
            "hourly": "pm2_5,pm10,dust,us_aqi",
            "timezone": "GMT",
            "forecast_days": 5,
            "past_days": 1,
        }
        air_data = fetch(AIR_URL, air_params)
        air_path = save_raw(air_data, "air", name, slot)
        saved_files.append(air_path.name)

    manifest = {
        "slot": slot,
        "finished_at": datetime.now(timezone.utc).isoformat(),
        "spots": len(locations),
        "files": saved_files,
    }

    manifest_path = RAW_DIR / f"slot={slot}" / "manifest.json"
    with manifest_path.open("w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    log.info(f"Saved {manifest_path}")
    log.info(f"Run finished: {len(saved_files)} files saved")


if __name__ == "__main__":
    main()