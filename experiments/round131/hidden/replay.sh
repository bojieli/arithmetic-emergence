#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 winding.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 wind_acquire.py >wind_acquire.log
fi
python3 run.py >run.log
python3 wind.py >wind.log
python3 check.py >check.log
shasum -a 256 -c replay.sha256
