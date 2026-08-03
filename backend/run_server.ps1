# Run FastAPI server (PowerShell)
Set-Location -Path (Split-Path -Path $MyInvocation.MyCommand.Definition -Parent)
. .venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
