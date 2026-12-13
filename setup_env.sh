#!/usr/bin/env bash
# Crée l'environnement Python du projet (macOS / Linux)
set -e
cd "$(dirname "$0")"
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium   # seulement pour check.py
echo "Environnement prêt. Activez-le avec : source .venv/bin/activate"
