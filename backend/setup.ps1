# Setup script for OctoFit Tracker backend
# Run this script after Python is installed

# Navigate to backend directory
Push-Location (Split-Path -Parent $MyInvocation.MyCommand.Path)

Write-Host "Creating Python virtual environment..." -ForegroundColor Green
python -m venv venv

Write-Host "Activating virtual environment..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

Write-Host "Installing requirements..." -ForegroundColor Green
pip install -r requirements.txt

Write-Host "Setup complete! The virtual environment is activated." -ForegroundColor Green
Pop-Location
