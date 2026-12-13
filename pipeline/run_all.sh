#!/usr/bin/env bash
# Reconstruit tout le tableau de bord à partir des sources (à lancer depuis pipeline/)
set -e
cd "$(dirname "$0")"
python extract_register.py   # sb.xlsx -> events.json
python vt.py                 # dates/lieux vTools -> vtools.json
python build_data.py         # nettoyage -> ev_clean.json
python data2.py              # unités, projets, prix, partenaires -> data.json
python fixnames.py           # corrections des noms d'événements
python crop.py               # logos et visuels découpés depuis poster.png -> img/
python assets.py             # photos compressées en base64 -> assets.json
python build.py              # -> ../index.html
