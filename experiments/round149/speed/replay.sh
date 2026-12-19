#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ];then python3 run_speed.py;fi
python3 compare.py >summary.txt
shasum -a 256 -c replay.sha256
python3 offset.py >offset.txt
shasum -a 256 -c offset.sha256
