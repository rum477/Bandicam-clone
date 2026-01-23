@echo off
REM Script to create a new release
REM This will trigger the GitHub Actions workflow to build and release

echo ==================================================
echo Desktop Recorder - Create Release
echo ==================================================
echo.

if "%1"=="" (
    echo Usage: create-release.bat ^<version^>
    echo Example: create-release.bat v1.0.0
    echo.
    echo This will:
    echo   1. Create a git tag with the version
    echo   2. Push the tag to GitHub
    echo   3. Trigger automatic build on Windows
    echo   4. Create a GitHub release with the .exe
    exit /b 1
)

set VERSION=%1

REM Validate version format
echo %VERSION% | findstr /R "^v[0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*$" >nul
if errorlevel 1 (
    echo Error: Version must be in format v1.0.0
    echo Example: v1.0.0, v2.1.3, etc.
    exit /b 1
)

echo Creating release: %VERSION%
echo.

REM Check if tag already exists
git rev-parse %VERSION% >nul 2>&1
if not errorlevel 1 (
    echo Error: Tag %VERSION% already exists
    echo Use a different version number or delete the existing tag:
    echo   git tag -d %VERSION%
    echo   git push origin :refs/tags/%VERSION%
    exit /b 1
)

REM Confirm
set /p CONFIRM="Create release %VERSION%? (y/N) "
if /i not "%CONFIRM%"=="y" (
    echo Cancelled
    exit /b 1
)

REM Create annotated tag
echo Creating git tag...
git tag -a "%VERSION%" -m "Release %VERSION%"

REM Push tag
echo Pushing tag to GitHub...
git push origin "%VERSION%"

echo.
echo ==================================================
echo Release %VERSION% created successfully!
echo ==================================================
echo.
echo GitHub Actions is now building the executable on Windows.
echo Check progress in your GitHub repository's Actions tab.
echo.
echo The release will be available in the Releases section.
echo.
echo Build typically takes 3-5 minutes.
pause
