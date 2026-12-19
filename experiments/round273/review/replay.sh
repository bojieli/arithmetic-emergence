#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c source.sha256
python3 independent.py >results.json
python3 schedule_check.py
shasum -a 256 -c result.sha256
