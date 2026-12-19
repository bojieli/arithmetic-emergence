#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 run.py
python3 predict.py >run.log
shasum -a 256 -c replay.sha256
