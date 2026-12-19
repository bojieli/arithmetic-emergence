#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 split.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 split.py --fresh >split.log
else
 python3 split.py >split.log
fi
python3 run.py >run.log
python3 check.py >check.log
shasum -a 256 -c replay.sha256
