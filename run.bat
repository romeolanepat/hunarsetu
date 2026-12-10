@echo off
cd /d "%~dp0"
if not exist .env (
  copy .env.example .env >nul
  echo Created .env - open it in Notepad and paste your key after OPENROUTER_API_KEY=
  echo Using Gemini instead? Paste it after GEMINI_API_KEY= on the line further down.
  echo Without a key the app still works, but with keyword rules, labelled not AI.
)
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
  echo Python 3 was not found. Install it from https://www.python.org/downloads/ and tick Add python.exe to PATH, then run this file again.
  pause
  exit /b 1
)
REM server.py opens the browser itself, only after it is listening.
%PY% server.py --open
if errorlevel 1 pause
