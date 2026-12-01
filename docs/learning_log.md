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