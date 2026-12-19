#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
python3 make.py
python3 run.py
python3 analyze.py >analysis.log
python3 sensitivity.py >sensitivity.log
shasum -a 256 -c replay.sha256
