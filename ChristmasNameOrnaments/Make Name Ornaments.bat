@echo off
title Name Ornaments
cd /d "%~dp0tools"
set PYTHONUTF8=1
python name_maker.py
if errorlevel 1 pause
