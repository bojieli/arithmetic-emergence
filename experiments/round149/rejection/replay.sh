#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 detune.sha256
if [ "${1:-}" != scores ]; then
 python3 collect.py >collect.log
 python3 extra.py >extra.log
fi
python3 predict.py
python3 score.py >score.log
python3 adaptive.py >adaptive.log
python3 precision.py >precision.log
shasum -a 256 -c replay.sha256
