@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" src\khazri\collect.py
if errorlevel 1 exit /b 1

".venv\Scripts\python.exe" src\khazri\load.py
if errorlevel 1 exit /b 1

cd dbt
"..\.venv\Scripts\dbt.exe" build