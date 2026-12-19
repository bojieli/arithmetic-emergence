#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 contrast.sha256 precision.sha256 gain.sha256 arrival.sha256
python3 make.py
python3 run.py > run.log
python3 contrast.py
python3 precision.py
python3 gain.py >/dev/null
python3 arrival.py
python3 score.py >scores.txt
python3 scale.py >scaling.txt
python3 timing.py >timing.txt
shasum -a 256 -c replay.sha256
