# Learning log

## 2026-11-30 — Project setup

- **Virtual environment (.venv):** a private Python just for this project, so package versions don't clash with other projects. Rebuild it with `pip install -r requirements.txt`.
- **requirements.txt:** the "recipe" of packages and exact versions. Share the recipe, not the .venv.
- **.gitignore:** files Git never tracks: .venv, data, .env (secrets), *.duckdb, __pycache__.
  A secret pushed once stays in Git history forever.
- **Git flow:** `add` picks changes → `commit` saves a snapshot → `push` uploads to GitHub.
  Always check `git status` before committing.
- **Problem I hit:** PowerShell blocked Activate.ps1 ("running scripts is disabled").
  Fix: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (lets my own scripts run).