@echo off
REM Water Buddy - One-click setup and run
REM Usage: Just double-click this file or run: setup_and_run.bat

echo ============================================
echo   Water Buddy - Setup and Run
echo ============================================
echo.

REM Install dependencies
echo [1/3] Installing dependencies...
python -m pip install --quiet customtkinter Pillow pycairo
if errorlevel 1 (
    echo ERROR: Failed to install dependencies. Make sure Python is installed.
    pause
    exit /b 1
)

REM Generate avatar assets (if not already generated)
echo [2/3] Generating avatar assets...
python generate_avatars.py

REM Run the app
echo [3/3] Starting Water Buddy...
echo.
python main.py
