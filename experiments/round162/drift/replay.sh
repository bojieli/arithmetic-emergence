#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ];then python3 run_drift.py;fi
python3 score_drift.py >summary.txt
shasum -a 256 -c replay.sha256
