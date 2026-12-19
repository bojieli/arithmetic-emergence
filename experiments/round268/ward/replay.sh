#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c sources.sha256
python3 -B trial.py > results.json
python3 -B folded.py > folded.json
python3 -B checks.py > checks.json
cat checks.json
