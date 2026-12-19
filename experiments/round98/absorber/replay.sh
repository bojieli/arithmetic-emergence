#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c test.sha256
shasum -a 256 -c followup.sha256
sh predict.sh
sh refine.sh
sh duration.sh
python3 analyze.py
shasum -a 256 -c data.sha256
