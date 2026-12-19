#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 noise.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 noise.py --fresh >noise.log
else
 python3 noise.py >noise.log
fi
python3 run.py >run.log
shasum -a 256 -c replay.sha256
