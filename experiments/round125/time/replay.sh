#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 spectral.py
python3 probe.py
python3 clock.py
python3 analyze.py
python3 compare.py
shasum -a 256 -c replay.sha256
