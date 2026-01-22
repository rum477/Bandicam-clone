@echo off
REM Setup script for Bandicam Clone

echo ========================================
echo   Bandicam Clone - Setup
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

echo Python found:
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not installed
    pause
    exit /b 1
)

echo Installing Python dependencies...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo.
    echo If PyAudio installation fails, you may need to:
    echo 1. Download the PyAudio wheel file from:
    echo    https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
    echo 2. Install it manually using: pip install PyAudio-X.X.X-cpXX-cpXX-win_amd64.whl
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo IMPORTANT: Make sure FFmpeg is installed and in your PATH
echo Download from: https://ffmpeg.org/download.html
echo.
echo To verify FFmpeg installation, run: ffmpeg -version
echo.
echo To start the application, run: run.bat
echo Or: python main.py
echo.
pause
