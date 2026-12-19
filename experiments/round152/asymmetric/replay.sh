#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 supplement.sha256
if [ "${1:-}" != --score ];then python3 run_asym.py;fi
python3 score_asym.py >summary.txt
shasum -a 256 -c replay.sha256
