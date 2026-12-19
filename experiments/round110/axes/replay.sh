#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 follow.sha256 ratio.sha256
python3 clocks.py
python3 ratio.py
python3 product.py
python3 follow.py
python3 lift.py
shasum -a 256 -c replay.sha256
