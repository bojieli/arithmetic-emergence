#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 identification.sha256 one.sha256 polarity.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 -B run.py >progress.log
 python3 -B one.py
 python3 -B polarity.py
fi
python3 -B score.py >summary.txt
python3 -B precision.py >precision.txt
python3 -B identify.py >identification.txt
python3 -B single.py >single.txt
python3 -B compare.py >comparison.txt
shasum -a 256 -c replay.sha256
