@echo off
echo ============================================
echo   JARVIS — Setup Script (Windows)
echo ============================================

echo.
echo [1/3] Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found. Install it from https://www.python.org
    pause
    exit /b 1
)

echo.
echo [2/3] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: pip install failed. Check your internet connection.
    pause
    exit /b 1
)

echo.
echo [3/3] Setup complete!
echo.
echo  *** IMPORTANT ***
echo  Open jarvis.py and replace YOUR_ANTHROPIC_API_KEY_HERE
echo  with your actual key from https://console.anthropic.com
echo.
echo  Then run:  python jarvis.py
echo.
pause
