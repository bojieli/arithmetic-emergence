#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 run.py
python3 analyze.py >analyze.log
python3 crossover.py
python3 check_frozen.py
shasum -a 256 -c replay.sha256
