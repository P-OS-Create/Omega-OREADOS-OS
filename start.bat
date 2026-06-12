@echo off
REM Ω‑OREADOS OS Launcher (Windows)

cd /d "%~dp0"

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing dependencies...
pip install -q -r requirements.txt

REM Optional: Ollama info
echo.
echo Info: To enable dream generation, install Ollama:
echo       https://ollama.ai/download
echo       Then: ollama pull llama3.2:3b
echo.

REM Boot the OS
echo Booting Omega-OREADOS OS...
python app.py

pause
