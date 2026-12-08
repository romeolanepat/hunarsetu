@echo off
cd /d "%~dp0"
if not exist .env (
  copy .env.example .env >nul
  echo Created .env - open it and paste your GEMINI_API_KEY. Without a key the app uses keyword rules ^(not AI^).
)
REM server.py opens the browser itself, only after it is listening.
where py >nul 2>nul && (py -3 server.py --open) || (python server.py --open)
if errorlevel 1 pause
