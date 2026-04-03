@echo off
chcp 65001 >nul

cd /d "%~dp0"
python caj2pdf_batch_gui.py %*
pause
