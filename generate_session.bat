@echo off
echo 🔐 DA VAULT - Generate New Session String
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Generate session
python session_generator.py

pause
