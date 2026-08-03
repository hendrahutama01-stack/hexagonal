# PowerShell setup script for backend virtual environment (Windows)
# Run in PowerShell (may need to allow script execution for this session):
#   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

python -m venv .venv

# Activate venv for this script
. .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install

Write-Host "Virtual environment and dependencies installed. Activate with '. .venv\Scripts\Activate.ps1'"