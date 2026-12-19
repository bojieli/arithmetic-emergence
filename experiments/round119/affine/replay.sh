#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 scaled.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 scaled.py >scaled.log
fi
python3 run.py >run.log
python3 assess.py >assess.log
python3 gradient.py
shasum -a 256 -c replay.sha256
