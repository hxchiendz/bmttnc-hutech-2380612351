@echo off
cd /d "%~dp0"
REM Bai 01: bat server va 2 client
start "SERVER - bai 01" cmd /k py server.py
timeout /t 3 >nul
start "CLIENT A" cmd /k py client.py
start "CLIENT B" cmd /k py client.py
