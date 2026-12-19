#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 acquire.py
python3 run.py >run.log
python3 check.py
shasum -a 256 -c replay.sha256
