@echo off
REM Setup script for OctoFit Tracker backend

echo Creating Python virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing requirements...
pip install -r requirements.txt

echo.
echo Setup complete! The virtual environment is activated.
echo.
pause
