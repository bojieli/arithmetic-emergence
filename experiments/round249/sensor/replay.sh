#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 design.sha256 second.sha256 secondcode.sha256 correction.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 -B acquire.py
 python3 -B extra.py
 python3 -B fresh.py
fi
python3 -B blind.py
python3 -B score.py >summary.txt
python3 -B second.py
python3 -B secondscore.py >secondsummary.txt
python3 -B dual.py
python3 -B dualscore.py >dualsummary.txt
python3 -B identity.py >identity.txt
python3 -B certificate.py >certificate.txt
shasum -a 256 -c replay.sha256
