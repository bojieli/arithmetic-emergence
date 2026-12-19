#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 transfer.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 holdout.py >holdout.log
fi
python3 run.py >run.log
python3 transfer.py >transfer.log
python3 leading.py
shasum -a 256 -c replay.sha256
