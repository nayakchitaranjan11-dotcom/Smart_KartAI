#!/bin/bash
# Mac / Linux one-click start
cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python)
if [ -z "$PY" ]; then echo "Install Python 3.10+ from https://www.python.org/downloads/ and run again."; read -p "Press Enter"; exit 1; fi
"$PY" launcher.py
read -p "Press Enter to close"
