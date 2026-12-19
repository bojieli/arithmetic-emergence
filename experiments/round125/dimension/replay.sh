#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
shasum -a 256 -c curvature.sha256
python3 general.py
python3 run.py >run.log
shasum -a 256 -c output.sha256
