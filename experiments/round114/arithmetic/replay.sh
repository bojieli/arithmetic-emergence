#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 hold.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 hold.py --fresh >hold.log
else
 python3 hold.py >hold.log
fi
python3 run.py >run.log
python3 check.py
shasum -a 256 -c replay.sha256
