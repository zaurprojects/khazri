# Decisions

## 2026-12-08 — Data source: Open-Meteo
Decision: use Open-Meteo for weather and air quality.
Why: it's free, no API key, easy to call, and has both weather and air for any spot.

## 2026-12-06 — Spot names
Decision: names like `baku_boulevard`, `sumgait_boulevard` (city + place).
Why: I'll add more Baku spots later, so just "baku" wouldn't be clear.

## 2026-12-06 — Slot folders
Decision: save each run in a folder per 6-hour slot (00, 06, 12, 18 UTC).
Why: I want to keep old forecasts to compare later. Same slot = overwrite, new slot = new folder.

## 2026-12-07 — Spots in a CSV
Decision: spots live in `locations.csv`, not in the code.
Why: adding a spot = adding a line, no code changes.

## 2026-12-08 — Branch per week
Decision: work on a `week-N` branch, merge to `main` with a pull request.
Why: `main` always works, even when my draft is broken.

## 2026-12-09 — Retries
Decision: retry temporary errors 3 times (waiting 2 s, then 4 s), stop right away on 4xx (except 429).
Why: a busy server can come back, but a wrong request won't fix itself.

## 2026-12-10 — DuckDB
Decision: use DuckDB as the database.
Why: free, just one file on my laptop, fast, and I can use SQL.

## 2026-12-11 — Running rules (MVP)
Decision: running only. Wind under 20 km/h, feels-like 15–25 °C, PM2.5 under 15.
Why: one sport is enough for now. 20 km/h wind is okay for Baku, 15–25 is comfy for running, and 15 is the WHO daily guideline for PM2.5.

## 2026-12-11 — Winter mode (Dec–Feb)
Decision: in winter, feels-like range is 5–15 °C instead of 15–25.
Why: Baku winters are cold, and with wind it feels even colder. With the right clothes, 5–15 is fine.
Update 2026-12-12: changed 0–15 → 5–15, because 0 is too cold with the wind.

## 2026-12-12 — Baku time for decisions
Decision: store time in UTC, but decide seasons, "tomorrow" and daytime hours in Baku time.
Why: UTC is 4 hours behind, so on 1 March Khazri would still think it's February.

## 2026-12-15 — Python 3.14
Decision: changed venv to 3.14 version of Python and dbt v1.
Why: because dbt does not support 3.15 yet and DuckDB plugin is built for v1.