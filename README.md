# Khazri

Khazri helps people in Baku decide whether the weather and air are good for outdoor activities.

It collects weather and air-quality forecasts from the free Open-Meteo API, stores them in a
DuckDB database, and answers one question: what's the best hour to run tomorrow?

## What works now
- Collects forecasts for every spot in `locations.csv`, saved per 6-hour slot (with retries and a log)
- Runs automatically 4 times a day with Windows Task Scheduler (`run_collect.bat`)
- Loads raw files into DuckDB (`load.py`), then dbt builds the staging tables and data mart
- Keeps every forecast version with its lead time, plus "what actually happened" for past hours
- Comfort rules live in one place (`dbt/seeds/comfort_rules.csv`), with a winter mode for Dec–Feb
- `best_hour_tomorrow`: the best hour to run tomorrow, for every spot
- Tests: 6 pytest + 7 dbt tests

![Pipeline lineage](docs/lineage.png)

## How to run
1. `python -m venv .venv` and activate it (Python 3.14)
2. `pip install -r requirements.txt`
3. `python src/khazri/collect.py`: get fresh forecasts
4. `python src/khazri/load.py`: load the raw files into DuckDB
5. `cd dbt` then `dbt seed` and `dbt build`: build and test all models
6. `dbt show --select best_hour_tomorrow`: see tomorrow's best hours
7. `python -m pytest` (from the project root): run the Python tests

## Limits
- "What actually happened" is the model's own estimate of past hours, not a real measurement.
- Runs only when the laptop is on or asleep, so missed slots leave gaps.