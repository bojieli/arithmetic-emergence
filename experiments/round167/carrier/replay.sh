#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 extra.sha256
if [ "${1:-}" != scores ];then python3 run.py >progress.log; python3 extra.py;fi
python3 score.py >summary.txt
python3 attribute.py >effects.txt
shasum -a 256 -c replay.sha256
