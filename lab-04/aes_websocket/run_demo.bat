@echo off
cd /d "%~dp0"
REM Mo rong cau 04: server va client
start "SERVER - AES WebSocket" cmd /k py server.py
timeout /t 2 >nul
start "CLIENT" cmd /k py client.py
