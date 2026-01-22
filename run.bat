@echo off
REM Batch file to run the Bandicam Clone application on Windows

echo ========================================
echo   Bandicam Clone - Screen Recorder
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo Starting application...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Check that all dependencies are installed: pip install -r requirements.txt
    pause
)
