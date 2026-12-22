@echo off
cd /d "%~dp0"
REM Bai 04: bat server va 2 client
start "SERVER - bai 04" cmd /k py server.py
timeout /t 2 >nul
start "CLIENT A" cmd /k py client.py
start "CLIENT B" cmd /k py client.py
