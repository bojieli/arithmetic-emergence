#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 cover.sha256
python3 sweep.py
python3 cover.py
python3 score.py > scores.txt
python3 bound.py > bound.txt
shasum -a 256 -c replay.sha256
