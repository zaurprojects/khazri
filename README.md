# Khazri

![CI](https://github.com/zaurprojects/khazri/actions/workflows/ci.yml/badge.svg?branch=main)

Khazri helps people in Baku decide whether the weather and air are good for outdoor activities.

It collects weather and air-quality forecasts from the free Open-Meteo API, stores them in a
DuckDB database, and answers one question: what's the best hour to run tomorrow?

## What works now
- Collects forecasts for every spot in `locations.csv`, saved per 6-hour slot (with retries and a log)
- Runs automatically 4 times a day with Windows Task Scheduler (`run_collect.bat`): collect → load → dbt build, so all tables stay fresh
- Loads raw files into DuckDB (`load.py`), then dbt builds the staging tables and data marts
- Keeps every forecast version with its lead time, plus "what actually happened" for past hours
- Comfort rules live in one place (`dbt/seeds/comfort_rules.csv`), with a winter mode for Dec–Feb
- `best_hour_tomorrow`: the best hour to run tomorrow, for every spot
- `forecast_accuracy`: how far off the forecasts were, by days ahead
- Tests: 6 pytest + 12 dbt tests
- CI with GitHub Actions: every push runs the logic tests and checks the dbt project
- Runs every 6 hours in Airflow (Docker): collect → load → dbt build, with retries. Windows Task Scheduler is the backup (`run_collect.bat`)
- `missing_slots.py`: finds the runs that were missed (backfill is in progress)

![Pipeline lineage](docs/lineage.png)

## Forecast accuracy

Khazri keeps every forecast version, so it can check old guesses against what happened.

| Days ahead | Wind error (avg, km/h) | Feels-like error (avg, °C) |
|---|---|---|
| 1 | 1.7 | 0.4 |
| 2–5 | 3.3–4.4 | 0.7–1.4 |
| 6–7 | ~10 | ~2 |

Takeaway: the "best hour tomorrow" pick is reliable; picks a week ahead are not.

## How to run
1. `python -m venv .venv` and activate it (Python 3.14)
2. `pip install -r requirements.txt`
3. `run_collect.bat`: collect, load and build everything in one go
Or with Airflow (needs Docker Desktop):
1. `cd airflow` then `docker compose up -d --build`
2. Open http://localhost:8080, switch on `khazri_pipeline`

Or step by step:
1. `python src/khazri/collect.py`: get fresh forecasts
2. `python src/khazri/load.py`: load the raw files into DuckDB
3. `cd dbt` then `dbt seed` and `dbt build`: build and test all models
4. `dbt show --select best_hour_tomorrow`: see tomorrow's best hours
5. `dbt show --select forecast_accuracy`: see forecast accuracy by days ahead
6. `python -m pytest` (from the project root): run the Python tests

## Limits
- "What actually happened" is the model's own estimate of past hours, not a real measurement.
- Accuracy numbers are based on about 2 weeks of December data at 2 spots, so they will change as more data comes in.
- Runs only when the laptop is on or asleep, so missed slots leave gaps.