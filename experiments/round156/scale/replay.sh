#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ];then python3 run_scale.py;fi
python3 score_scale.py >summary.txt
shasum -a 256 -c replay.sha256
