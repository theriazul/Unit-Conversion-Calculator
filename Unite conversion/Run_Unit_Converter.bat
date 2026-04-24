@echo off
cd /d "%~dp0"
title Unit Conversion Calculator

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 units_gui4.py
    goto end
)

where python >nul 2>nul
if %errorlevel%==0 (
    python units_gui4.py
    goto end
)

echo Python is not installed or not added to PATH.
echo.
echo Please install Python 3, then run this file again.
pause

:end
