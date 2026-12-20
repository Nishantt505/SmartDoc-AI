@echo off
setlocal
cd /d "%~dp0"
echo SmartDoc AI - Windows setup
where py >nul 2>nul
if %errorlevel%==0 (
  py -3.12 --version >nul 2>nul
  if not errorlevel 1 (set "PY=py -3.12" & goto found)
)
where python >nul 2>nul

if errorlevel 1 (echo Install Python 3.12 from https://www.python.org/downloads/ & pause & exit /b 1)
python -c "import sys; raise SystemExit(0 if (3,10)<=sys.version_info[:2]<(3,14) else 1)"
if errorlevel 1 (echo Python 3.12 recommended. Install it and retry. & pause & exit /b 1)
set "PY=python"
:found
if not exist "venv\Scripts\python.exe" (%PY% -m venv venv || goto failed)
call "venv\Scripts\activate.bat"
python -m pip install --upgrade pip || goto failed
pip install -r requirements.txt || goto failed
if not exist ".env" copy ".env.example" ".env" >nul
python verify_setup.py || goto failed
echo Setup complete. Install Ollama, then run: ollama pull llama3.2:3b
echo Finally double-click run.bat
pause
exit /b 0
:failed
echo Setup failed. Share the error shown above.
pause
exit /b 1






















