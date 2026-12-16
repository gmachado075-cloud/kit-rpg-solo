@echo off
cd /d "%~dp0"
python player\servidor.py
if errorlevel 1 pause
