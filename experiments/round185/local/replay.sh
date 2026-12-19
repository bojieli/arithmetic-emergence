#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 secondary.sha256
python3 -B acquire.py "$@"
python3 -B secondary.py
shasum -a 256 -c commit.sha256 secondcommit.sha256
python3 -B score.py >summary.txt
python3 -B symmetry.py >symmetry.txt
python3 -B bound.py >bound.txt
if [ "${1:-}" = "--fresh" ]; then python3 -B check.py >check.txt; fi
shasum -a 256 -c replay.sha256
