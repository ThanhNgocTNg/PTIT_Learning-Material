@echo off
chcp 65001 > nul
cd /d "%~dp0"
echo Đang khởi chạy Elearning Content Factory Agent...
.\.venv\Scripts\streamlit.exe run app_ui.py
pause
