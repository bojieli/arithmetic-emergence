#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 rank.py >summary.txt
shasum -a 256 -c replay.sha256
