#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 generate.py
python3 free.py
python3 slices.py
python3 analyze.py >/dev/null
shasum -a 256 -c replay.sha256
