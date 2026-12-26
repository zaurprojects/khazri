import json
from pathlib import Path
from collect import fetch
from datetime import datetime, timedelta

slot = "2026-12-25T06"
run_time = datetime.strptime(slot, "%Y-%m-%dT%H") - timedelta(hours=6)
run = run_time.strftime("%Y-%m-%dT%H:%M")
print(run)

URL = "https://single-runs-api.open-meteo.com/v1/forecast"

params = {
    "latitude": 40.3681,
    "longitude": 49.8435,
    "hourly": "temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,precipitation",
    "timezone": "GMT",
    "forecast_days": 7,
    "models": "ecmwf_ifs",
    "run": run,
}

data = fetch(URL, params)
times = data["hourly"]["time"]
print(len(times), times[0], times[-1])

folder = Path("data/backfill") / f"slot={slot}"
folder.mkdir(parents=True, exist_ok=True)

file = folder / "weather_baku_boulevard.json"
file.write_text(json.dumps(data, indent=2))
print("Saved", file)