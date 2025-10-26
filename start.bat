@echo off
echo ================================
echo AI Gesture Control System
echo ================================
echo.

cd /d "%~dp0"

REM Activate virtual environment if it exists
if exist ".venv311\Scripts\activate.bat" (
    echo Activating virtual environment...
    call .venv311\Scripts\activate.bat
)

echo Starting gesture control...
echo.
python main.py

pause
