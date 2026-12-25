#!/bin/sh
# Rebuilds the app from the notes. Needs Python 3.8+ and Node. No other packages.
set -e
cd "$(dirname "$0")"
python3 tools/notes.py     # checks every note against the Greek, writes build/notes.json
node tools/content.js      # joins the notes and guide pages into app/content.js
python3 tools/build.py     # writes site/ (website and phone app) and dist/ (offline copies)
