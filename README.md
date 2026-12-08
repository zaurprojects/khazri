# Khazri

Khazri helps people in Baku decide whether the weather and air are good for outdoor activities.

It collects weather and air-quality forecasts from the free Open-Meteo API four times a day
and saves them as raw files (a database comes next).

**Status:** work in progress, Week 1 of 12 done (data collection).

## How to run
1. `python -m venv .venv` and activate it
2. `pip install -r requirements.txt`
3. `python src/khazri/collect.py`