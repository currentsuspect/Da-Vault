@echo off
echo 🔐 DA VAULT - Starting Media Downloader Bot
echo ==========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start the bot
python main.py

pause
