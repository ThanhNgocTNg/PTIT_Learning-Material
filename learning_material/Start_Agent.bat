@echo off
chcp 65001 > nul
cd /d "d:\Tài nguyên học tập\learning_material"
echo Đang khởi chạy Elearning Content Factory Agent...
.\.venv\Scripts\streamlit.exe run app_ui.py
pause
