# Learning log

## 2026-11-30 — Project setup

- `.venv` = a private Python for this project only.
- `requirements.txt` = the list of packages. Use it to rebuild `.venv`.
- `.gitignore` = files Git skips (.venv, data, .env). Never push secrets!
- Git: `add` → `commit` → `push`. Check `git status` first.
- PowerShell blocked the venv script. Fix: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## 2026-12-01 — First forecast saved

- The API uses the nearest grid point, not my exact spot (about 6 km away).
- JSON = dicts inside dicts. `["key"]` opens, `len()` counts, `[0]` = first item.
- 7 days × 24 hours = 168 values. Check counts!
- Data is in UTC. 00:00 UTC = 04:00 Baku.
- f-string: `f"file_{name}.json"`. Inside `{ }` goes a variable, not text.
- Always run from the `khazri` folder, or files go to the wrong place.
- No `(.venv)` = wrong Python = error.
- "w" overwrites the old file.

## 2026-12-02 — Air quality added

- Got a 400 error: I had spaces in `"pm2_5, pm10"`. No spaces allowed!
- 400 = my request is wrong. 500 = the server's problem.
- Read the URL in the error: `+` = space, `%2C` = comma.
- `response.text` shows why the server said no.
- Air data uses a different grid point than weather (40.4, 49.8).
- 5 days × 24 = 120 values. ✅
- `len(dict.keys())` counts keys, `len(list)` counts items. Different things!
- `[:24]` = the first 24 items (a "slice").
- Questions to check later:
  - Air values go up in even steps → probably filled in between 3-hour points?
  - PM2.5 looks very low (0.3–2.7) → is the model underestimating Baku?

## 2026-12-06 — Functions and slot folders

- **Function:** a block of code that does one job, like a machine (inputs → output).
  It stops me from repeating the same code over and over (DRY: Don't Repeat Yourself).
- **Slot folders:** so I don't overwrite one file again and again. Each run goes into a
  folder for its slot (4 times a day: 00, 06, 12, 18 UTC). Same slot = overwritten,
  new slot = new folder, so I keep history to compare forecasts later.
- **Get the slot once:** a run can take a few seconds. If the clock passes a slot
  boundary mid-run, files could land in different folders. Getting the slot once keeps
  the whole run in one folder.

  ## 2026-12-07 — All spots in one run
- Moved spots to `locations.csv`. Each row becomes a dict.
- CSV values come as text, so I use `float()` for coordinates.
- A loop runs the same code for every spot.
- Read the CSV once, use it for both the loop and the count.
- Manifest = a receipt for each run. No receipt = the run crashed.

## 2026-12-08 — README, decisions, branches
- README says what Khazri is, who it's for, and where it stands. Update it when something new works.
- Decisions log = what I chose and why. Helps in interviews.
- Branch = draft notebook, `main` = clean notebook.

## 2026-12-09 — Retries and logging
- `try / except` = try something, and if it fails, handle it instead of crashing.
- Retry only temporary stuff (timeouts, 429, 5xx). 4xx = my mistake, stop.
- Bare `raise` throws the same error again.
- Logging = a logbook with time and level (INFO, WARNING, ERROR). Saved to `logs/`.
- `StreamHandler` vs `StreamHandler()`: without `()` it's just the recipe, not the cake.
- Moving the project folder broke the venv. Fix: rebuild it with `requirements.txt`.

## 2026-12-10 — Tests and the first pull request
- A test is a quiz: give an input, expect an answer, pytest checks it.
- `assert` = "this must be true or stop".
- `main()` + `if __name__ == "__main__":` so importing the file doesn't start a real run.
- `monkeypatch` swaps something for a fake (a stunt double), like a `requests.get` that always fails.
- First pull request merged into `main`.

## 2026-12-10 — DuckDB basics
- DuckDB can read JSON files directly with SQL.
- `UNNEST` turns lists into rows (one row per hour).
- `ORDER BY ... DESC LIMIT 1` = the top row.

## 2026-12-11 — Database and MVP
- `duckdb.connect("khazri.duckdb")` opens the database file; `con` is the key to it.
- Grain = what one row means. raw = 1 row per spot per slot; staging = 1 row per hour per spot per slot.
- The chain: files → raw tables → staging tables.
- `regexp_extract` pulls the spot name out of the file name.
- `r"""..."""` keeps backslashes as they are.
- WHERE inside CREATE throws data away. Keep raw full, filter when asking.
- `JOIN` matches weather and air by slot + spot + time.
- `CASE WHEN` = if/else in SQL (winter mode).
- `count(*) FILTER (WHERE ...)` shows which rule blocks everything.
- MVP works: best hour to run tomorrow.

## 2026-12-13 — Bug hunt
- Two filters with AND: the result is between 0 and the smaller count.
- My air test was counting weather tables. When a test fails, check the test too.
- `CREATE OR REPLACE` rebuilds from scratch, so loading twice gives the same counts.

## 2026-12-20 — Forecast accuracy

- Compared old forecasts with what really happened. Same spot + same hour, then forecast minus observed = error.
- Lead time = how far ahead the forecast was made. Positive = guess, negative = already happened.
- MAE = average error without the sign, so +9 and -9 don't cancel out. Bias = average error with the sign, shows if it usually guesses too high or too low.
- Result: wind is about 1.7 km/h off for tomorrow, about 10 km/h off 6-7 days ahead. So "best hour tomorrow" can be trusted, a week ahead can't.
- Tables don't refresh by themselves. load.py and dbt build only run when started. Now run_collect.bat runs collect, load and dbt together.
- dbt --select only builds the models I name, not the ones before them.
- If dbt doesn't find tests, check the file name and folder. It doesn't show an error, it just skips them.
- Limit: only about 2 weeks of December data, and "observed" is the model's own estimate, not a real sensor.

## Week 7: CI (Dec 22)

- CI = GitHub starts a fresh computer on every push, installs my project and runs the checks.
- It only has what's in the repo. My data is gitignored, so CI runs the logic tests and dbt parse, not the data tests.
- Broke the slot logic on purpose: CI turned red. Fixed it with git revert, which cancels a commit with a new commit.

## Week 8: Airflow (Dec 26)

- Airflow runs the steps in order and retries only the one that failed.
- It needs Docker on Windows. Docker is like a small separate computer.
- dbt failed in Docker because it reused files made by Windows. Fixed it with a separate target folder.
- Started week 9: 44 of 81 runs were missed, because the laptop was off or it wasn't automatic yet.

## Week 9: Backfill (Dec 31)

- Backfill = filling in data that was missed. I filled 47 missed runs.
- Use the forecast from 6 hours before, because the newer one wasn't published yet. Otherwise it's look-ahead bias.
- My first backfill looked bad because it used another weather model. With the same model family (ICON), the error for tomorrow went from 4.5 to 2.3.
- Predict the number before counting. That's how I found a shorter forecast.

## Week 10: Dashboard (Dec 31)

- Streamlit turns a Python file into a web page.
- An empty table looks broken, so the page explains why there is no good hour.
- I thought it was the wind, but the data showed it was too cold. Check before you believe.