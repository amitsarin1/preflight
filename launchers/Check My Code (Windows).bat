@echo off
REM preflight one-click launcher (Windows).
REM Installs preflight for the current user if needed, asks for your project
REM folder, scans it, and opens the report.
title preflight - is your project ready to ship?
echo preflight - is your project ready to ship?
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo Python 3 is required. Install it from https://www.python.org/downloads/
  echo IMPORTANT: tick "Add Python to PATH" during install, then run this again.
  pause
  exit /b 1
)

python -m preflight --version >nul 2>nul
if errorlevel 1 (
  echo First run - installing preflight for your user, one time...
  if exist "%~dp0..\pyproject.toml" (
    python -m pip install --user --quiet "%~dp0.."
  ) else (
    python -m pip install --user --quiet preflight
  )
)

set /p FOLDER=Drag your project folder into this window, then press Enter:
set FOLDER=%FOLDER:"=%
if not exist "%FOLDER%" (
  echo That doesn't look like a folder: %FOLDER%
  pause
  exit /b 1
)

echo.
python -m preflight "%FOLDER%"
if exist "%FOLDER%\preflight_report.md" start "" "%FOLDER%\preflight_report.md"
echo.
pause
