#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 check.py protocol.sha256 delayed.sha256 precision.sha256 sensitive.sha256
if [ "${1:-}" != scores ];then
 python3 run.py >run.log
 python3 precision.py
 python3 sensitive.py >sensitive.log
fi
python3 audit.py >audit.log
python3 scalar.py >scalar.log
python3 score.py >score.log
python3 summary.py >summary.log
python3 contrast.py >contrast.log
python3 scoretest.py >scoretest.log
if [ "${1:-}" = scores ];then python3 check.py replay.sha256;fi
