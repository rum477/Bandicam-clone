@echo off
REM Desktop Recorder - Windows Build Script
REM Double-click this file to build the executable

echo ============================================================
echo Desktop Recorder - Build Script
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Install/upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install requirements
echo Installing dependencies...
echo This may take a few minutes...
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies!
    pause
    exit /b 1
)

echo.
echo [OK] Dependencies installed successfully
echo.

REM Clean previous builds
if exist build (
    echo Cleaning build directory...
    rmdir /s /q build
)

if exist dist (
    echo Cleaning dist directory...
    rmdir /s /q dist
)

echo.
echo ============================================================
echo Building executable...
echo ============================================================
echo.

REM Build with PyInstaller
pyinstaller --onefile --windowed --name=DesktopRecorder recorder.py

if errorlevel 1 (
    echo.
    echo ============================================================
    echo [ERROR] Build failed!
    echo ============================================================
    pause
    exit /b 1
)

echo.
echo ============================================================
echo Build successful!
echo ============================================================
echo.
echo Executable location: %CD%\dist\DesktopRecorder.exe
echo.
echo You can now run the application from the 'dist' folder
echo.
pause
