#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 timing.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 timing.py --fresh >timing.log
else
 python3 timing.py >timing.log
fi
python3 run.py >run.log
python3 forecast.py >forecast.log
shasum -a 256 -c replay.sha256
