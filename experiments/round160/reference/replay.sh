#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 extension.sha256
if [ "${1:-}" != scores ];then
 python3 build.py
 python3 run.py >run.log
fi
python3 score.py >score.log
python3 summary.py >summary.log
shasum -a 256 -c replay.sha256
