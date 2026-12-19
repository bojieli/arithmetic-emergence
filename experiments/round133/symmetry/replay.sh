#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 derivative.sha256
python3 edges.py
python3 little.py
python3 ranks.py
python3 intervals.py
shasum -a 256 -c replay.sha256
