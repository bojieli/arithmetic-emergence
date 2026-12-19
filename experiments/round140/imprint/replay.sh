#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 smooth.sha256 power.sha256
if [ "${1:-}" != --score ];then
 python3 acquire.py
 python3 smooth.py
 python3 power.py
fi
python3 score.py >scores.txt
python3 smooth_score.py >smooth.txt
python3 power_score.py >power.txt
shasum -a 256 -c replay.sha256
