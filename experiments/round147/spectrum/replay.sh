#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 theory.sha256
if [ "${1:-}" != --score ]; then python3 waves.py;fi
python3 score_waves.py >log.txt
python3 transfer.py >theory.txt
shasum -a 256 -c replay.sha256
