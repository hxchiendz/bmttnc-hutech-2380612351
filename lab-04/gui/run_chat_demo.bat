@echo off
cd /d "%~dp0"
REM Mo rong cau 01: server bai 01 va 2 cua so chat
start "SERVER - bai 01" cmd /k py ..\aes_rsa_socket\server.py
timeout /t 3 >nul
start "" py chat_gui.py
start "" py chat_gui.py
