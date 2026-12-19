#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 dispersion.py >dispersion.log
if [ "${1:-}" != scores ]; then
 python3 make.py
 python3 run.py >run.log
fi
python3 analyze.py >stats.log
shasum -a 256 -c replay.sha256
