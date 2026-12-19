#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 spectra.py
python3 evolve.py
python3 validate.py
python3 analyze.py
python3 cancellation.py
shasum -a 256 -c replay.sha256
