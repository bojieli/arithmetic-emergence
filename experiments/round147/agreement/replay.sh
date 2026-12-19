#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ]; then python3 mixed.py;fi
python3 agree.py >summary.txt
python3 selection.py >selection.log
shasum -a 256 -c replay.sha256
