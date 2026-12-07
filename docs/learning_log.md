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