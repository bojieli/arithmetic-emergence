#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != --score ]; then python3 run_pairs.py;fi
python3 analyze.py >summary.txt
python3 effect.py >effect.txt
shasum -a 256 -c replay.sha256
