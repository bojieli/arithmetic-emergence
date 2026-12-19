#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset RESUME
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
if [ "${1:-}" != scores ]; then
 python3 make.py
 python3 run.py >run.log
fi
python3 score.py >score.log
python3 stats.py >stats.log
shasum -a 256 -c replay.sha256
