# Khazri

Khazri helps people in Baku decide whether the weather and air are good for outdoor activities.

It collects weather and air-quality forecasts from the free Open-Meteo API, stores them in a
DuckDB database, and answers one question: what's the best hour to run tomorrow?

## What works now
- Collects forecasts for every spot in `locations.csv`, saved per 6-hour slot (with retries and a log)
- Runs automatically 4 times a day with Windows Task Scheduler (`run_collect.bat`)
- Loads them into DuckDB and turns them into one row per hour
- Keeps every forecast version with its lead time, plus "what actually happened" for past hours
- Finds tomorrow's best hour to run (with a winter mode for Dec–Feb)
- 6 automated tests

## How to run
1. `python -m venv .venv` and activate it
2. `pip install -r requirements.txt`
3. `python src/khazri/collect.py`: get fresh forecasts
4. `python src/khazri/load.py`: load them and show the best hour
5. `python -m pytest`: run the tests

## Limits
- "What actually happened" is the model's own estimate of past hours, not a real measurement.
- Runs only when the laptop is on or asleep, so missed slots leave gaps.