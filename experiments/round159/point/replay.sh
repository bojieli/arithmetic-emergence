#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ];then python3 run_point.py;fi
python3 score_point.py >summary.txt
python3 sensitivity.py >sensitivity.txt
shasum -a 256 -c replay.sha256
