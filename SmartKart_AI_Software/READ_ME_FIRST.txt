SMARTKART AI  -  HOW TO RUN  (no technical knowledge needed)
=============================================================

WINDOWS
  1. Extract the ZIP (right-click > Extract All).
  2. Open the extracted folder and DOUBLE-CLICK:   START_SmartKart.bat
  3. Wait 1-3 minutes the first time. The website opens in your browser by itself.
     (If Windows shows "protected your PC", click More info > Run anyway.)
  4. To stop: close the black window (or press Ctrl+C in it).

MAC / LINUX
  Open Terminal in this folder and run:   bash start.sh

Python is the only requirement (version 3.10 or newer).
If it is missing, the launcher tries to install it automatically; otherwise it
tells you to install it from https://www.python.org/downloads/
(tick "Add python.exe to PATH").

LOGIN ACCOUNTS (password for all:  password123)
  customer   -> the shopping website
  admin      -> admin dashboard
  delivery   -> delivery partner panel

SAME WEBSITE LATER: just double-click START_SmartKart.bat again (starts in seconds).

FOLDERS
  SmartKartAI/        the website source code (Django project)
  installer_wheels/   packages for offline installation
  launcher.py         the program that does everything automatically
  launcher_log.txt    created on start; send this if anything fails
Optional store-manager desktop console: SmartKartAI\desktop\run_desktop.bat
