#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 frozen.sha256
if [ "${1:-}" = "--fresh" ]; then python3 -B acquisition.py; fi
python3 -B spectrum.py >spectrum.txt
python3 -B blind.py
shasum -a 256 -c commit.sha256
python3 -B score.py >summary.txt
python3 -B verify.py >verify.txt
shasum -a 256 -c replay.sha256
