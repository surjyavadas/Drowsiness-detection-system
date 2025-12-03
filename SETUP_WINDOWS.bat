@echo off
REM =========================================================================
REM   Drowsiness Detector - Quick Setup Batch Script for Windows
REM   Run this file to automatically set up the project
REM =========================================================================

cls
echo.
echo =========================================================================
echo                  DROWSINESS DETECTOR - SETUP
echo =========================================================================
echo.
echo This script will install Python dependencies for the project.
echo Make sure Python 3.10+ is installed and in your PATH!
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please download and install Python 3.10+ from:
    echo https://www.python.org/downloads/
    echo.
    echo During installation, MAKE SURE to check:
    echo [ ] Add Python to PATH
    echo.
    pause
    exit /b 1
)

echo =========================================================================
echo Step 1: Checking Python Version
echo =========================================================================
python --version
echo.

REM Install pip upgrades
echo =========================================================================
echo Step 2: Upgrading pip
echo =========================================================================
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo =========================================================================
echo Step 3: Installing Dependencies from requirements.txt
echo =========================================================================
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)
echo.

REM Generate alarm sound
echo =========================================================================
echo Step 4: Generating Alarm Sound
echo =========================================================================
python generate_alarm.py
echo.

REM Complete
echo =========================================================================
echo SUCCESS: Setup completed!
echo =========================================================================
echo.
echo To start the Drowsiness Detector, run:
echo    python main.py
echo.
echo Press any key to close this window...
pause >nul
