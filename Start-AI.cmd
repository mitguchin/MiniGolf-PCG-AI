@echo off
cd /d "%~dp0"
setlocal
py -3 -c "import openpyxl" || (echo Install Python 3 and run py -3 -m pip install openpyxl & pause & exit /b 1)
set "LAN_MODE="
if "%~1"=="--lan" set "LAN_MODE=--lan"
powershell.exe -NoProfile -Command "if (-not $env:OPENAI_API_KEY) { $secret=Read-Host 'OpenAI API key (Enter to skip)' -AsSecureString; if ($secret.Length) { $env:OPENAI_API_KEY=[System.Net.NetworkCredential]::new('', $secret).Password } }; py -3 .\server.py --open %LAN_MODE%"
if errorlevel 1 pause
