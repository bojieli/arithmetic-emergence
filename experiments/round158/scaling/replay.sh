#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 analysis.py >summary.txt
shasum -a 256 -c replay.sha256
