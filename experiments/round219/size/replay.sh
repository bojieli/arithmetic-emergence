#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 frozen.sha256 quadratic.sha256
if [ "${1:-}" = "--fresh" ]; then python3 -B simulate.py; fi
python3 -B blind.py >blind.log
python3 -B score.py >summary.txt
python3 -B series.py >series.txt
shasum -a 256 -c series.sha256
python3 -B verifyratio.py >ratio.txt
python3 -B proof.py >proof.txt
python3 -B tolerance.py >tolerance.txt
shasum -a 256 -c replay.sha256
