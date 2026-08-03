@echo off
REM Batch script to create venv and install dependencies (Windows CMD)
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install

echo Virtual environment and dependencies installed. Activate with .venv\Scripts\activate.bat