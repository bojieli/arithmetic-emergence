#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
if test -f followup.sha256;then shasum -a 256 -c followup.sha256;fi
if [ "${1:-}" != scores ];then python3 run.py >progress.log;fi
python3 score.py >summary.txt
python3 combine.py >combined.txt
shasum -a 256 -c replay.sha256
