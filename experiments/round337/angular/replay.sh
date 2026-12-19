#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 -B angle.py > angle.txt
python3 -B score.py > scores.txt
python3 -B symmetry.py > symmetry.txt
