#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 modal.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 modal_acquire.py
fi
python3 run.py >run.log
python3 audit.py >audit.log
shasum -a 256 -c replay.sha256
