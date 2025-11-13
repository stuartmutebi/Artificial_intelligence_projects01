@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
  py run_all.py
) else (
  where python >nul 2>nul
  if %errorlevel%==0 (
    python run_all.py
  ) else (
    echo Could not find Python. Install Python or run: py run_all.py
    pause
  )
)


