#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
fi
python3 run.py >run.log
python3 kernel.py >kernel.log
shasum -a 256 -c replay.sha256
