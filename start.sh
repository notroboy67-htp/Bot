#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required."
  exit 1
fi

python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

if [[ ! -f .env ]]; then
  cp .env.example .env
  echo "Created .env. Edit it and set BOT_TOKEN and ADMIN_IDS, then run ./start.sh again."
  exit 0
fi

python3 bot.py
