import json
from datetime import datetime, timedelta
from pathlib import Path

from collect import fetch, load_locations
from missing_slots import get_missing_slots

URL = "https://single-runs-api.open-meteo.com/v1/forecast"


def backfill_slot(slot, spot):
    run_time = datetime.strptime(slot, "%Y-%m-%dT%H") - timedelta(hours=6)

    params = {
        "latitude": spot['latitude'],
        "longitude": spot['longitude'],
        "hourly": "temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,precipitation",
        "timezone": "GMT",
        "forecast_days": 7,
        "models": "icon_seamless",
        "run": run_time.strftime("%Y-%m-%dT%H:%M"),
    }
    data = fetch(URL, params)

    folder = Path("data/backfill") / f"slot={slot}"
    folder.mkdir(parents=True, exist_ok=True)
    file = folder / f"weather_{spot['name']}.json"
    file.write_text(json.dumps(data, indent=2))
    empty = data["hourly"]["wind_speed_10m"].count(None)
    print("Saved", file, "| empty hours:", empty)

if __name__ == "__main__":
    for slot in get_missing_slots():
        for spot in load_locations():
            backfill_slot(slot, spot)