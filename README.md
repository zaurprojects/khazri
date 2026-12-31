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
- Backfill: finds missed runs (`missing_slots.py`) and fills them with old weather forecasts (`backfill.py`), kept separate from the live ones
- Dashboard (Streamlit): best hours, tomorrow's wind and temperature, and forecast accuracy

![Dashboard](docs/dashboard.png)

![Pipeline lineage](docs/lineage.png)

## Forecast accuracy

Khazri keeps every forecast version, so it can check old guesses against what happened.

| Days ahead | Wind error (average, km/h) |
|---|---|
| 1 | 1.6 |
| 2 | 3.1 |
| 3 | 4.0 |
| 4 | 4.7 |
| 5 | 5.3 |
| 6 | 5.8 |
| 7 | 7.2 |

Takeaway: the closer the day, the better the forecast. Live forecasts only, December 6–31, 2 spots.

## How to run
1. `python -m venv .venv` and activate it (Python 3.14)
2. `pip install -r requirements.txt`
3. `run_collect.bat`: collect, load and build everything in one go
Or with Airflow (needs Docker Desktop):
1. `cd airflow` then `docker compose up -d --build`
2. Open http://localhost:8080, switch on `khazri_pipeline`

Or step by step:
1. `python src/khazri/collect.py`: get fresh forecasts
2. `python src/khazri/backfill.py`: fill missed runs (optional)
3. `python src/khazri/load.py`: load the raw files into DuckDB
4. `cd dbt` then `dbt seed` and `dbt build`: build and test all models
5. `dbt show --select best_hour_tomorrow`: see tomorrow's best hours
6. `dbt show --select forecast_accuracy`: see forecast accuracy by days ahead
7. `python -m pytest` (from the project root): run the Python tests
8. Dashboard: `python -m streamlit run app/streamlit_app.py`

## Limits
- "What actually happened" is the weather model's own estimate, not a real sensor, so the real errors are probably larger.
- Air-quality forecasts from missed runs can't be filled.