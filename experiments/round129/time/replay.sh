#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 clocks.py
python3 rays.py >rays.log
python3 sidebands.py
python3 analyze.py
shasum -a 256 -c replay.sha256
