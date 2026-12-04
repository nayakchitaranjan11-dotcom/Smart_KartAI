@echo off
setlocal
title SmartKart AI
cd /d "%~dp0"
echo.
if not exist "launcher.py" (
  echo Please EXTRACT the ZIP first ^(right-click ^> Extract All^), then double-click this file again.
  pause & exit /b 1
)

set "PYCMD="
py -3 --version >nul 2>&1 && set "PYCMD=py -3"
if not defined PYCMD (
  python --version >nul 2>&1 && set "PYCMD=python"
)
if not defined PYCMD goto :nopython

%PYCMD% launcher.py
if errorlevel 1 pause
exit /b 0

:nopython
echo Python is not installed on this computer. Trying to install it automatically ...
winget install -e --id Python.Python.3.12 --scope user --silent --accept-package-agreements --accept-source-agreements
echo.
echo ------------------------------------------------------------
echo If Python was installed, CLOSE this window and double-click
echo START_SmartKart.bat once more.
echo If it was not, install Python 3.12 from https://www.python.org/downloads/
echo ^(tick "Add python.exe to PATH"^), then double-click this file again.
echo ------------------------------------------------------------
pause
