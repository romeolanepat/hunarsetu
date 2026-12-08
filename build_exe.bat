@echo off
rem Builds both a --onedir (preferred) and a --onefile executable into dist\
cd /d "%~dp0"
if not exist .venv (
  py -m venv .venv
  .venv\Scripts\python -m pip install -r requirements.txt
)
.venv\Scripts\python -m PyInstaller --noconfirm --clean --onedir  --name HunarSetu         --add-data "static;static" --add-data "data;data" app.py
.venv\Scripts\python -m PyInstaller --noconfirm --clean --onefile --name HunarSetu-onefile --add-data "static;static" --add-data "data;data" app.py
echo.
echo Done. Run dist\HunarSetu\HunarSetu.exe (onedir) or dist\HunarSetu-onefile.exe
