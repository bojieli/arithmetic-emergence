#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 leading.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 modal_acquire.py >modal_acquire.log
fi
python3 run.py >run.log
python3 modal.py >modal.log
python3 compare.py >compare.log
python3 leading.py >leading.log
shasum -a 256 -c replay.sha256
