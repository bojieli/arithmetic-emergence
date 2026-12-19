#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ];then python3 run_schedule.py;fi
python3 score_schedule.py >summary.txt
python3 exact.py >exact.txt
shasum -a 256 -c replay.sha256
