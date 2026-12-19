#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 compact.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 extra.py
fi
python3 score.py >run.log
python3 compact.py >compact.log
python3 analytic.py >analytic.log
shasum -a 256 -c replay.sha256
