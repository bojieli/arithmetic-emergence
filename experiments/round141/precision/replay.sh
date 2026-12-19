#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c fix.sha256
head -1 protocol.sha256 | shasum -a 256 -c -
if [ "${1:-}" != --score ];then python3 measure.py;fi
python3 score.py >summary.txt
shasum -a 256 -c replay.sha256
