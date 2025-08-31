@echo off
REM Run the HRM-Gemini AI Console Application

echo Starting HRM-Gemini AI Console...
echo ===================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.8 or later and try again.
    pause
    exit /b 1
)

REM Check if required packages are installed
echo Checking for required packages...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Set environment variables if needed
set PYTHONPATH=%~dp0

REM Run the application
echo.
echo Starting HRM-Gemini AI...
echo =========================
python hrm_console.py

REM Pause to see any error messages
if %ERRORLEVEL% neq 0 (
    echo.
    echo HRM-Gemini AI encountered an error (Error Code: %ERRORLEVEL%)
    pause
)
