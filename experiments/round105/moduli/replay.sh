#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 difference.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 direct.py
 python3 acquire.py
 python3 diffjobs.py
fi
python3 run.py >run.log
shasum -a 256 -c replay.sha256
