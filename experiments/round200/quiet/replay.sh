#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 sparse.sha256 validation.sha256
if [ "${1:-}" = "--fresh" ]; then python3 -B generate.py >generation.log; fi
if [ "${1:-}" != "--score-only" ]; then
 python3 -B bank.py
 python3 -B build.py >progress.log
 python3 -B validation.py >fresh.log
fi
shasum -a 256 -c commit.sha256 sparsecommit.sha256 validationcommit.sha256
python3 -B score.py >summary.txt
python3 -B sparse_score.py >sparse.txt
python3 -B clockcheck.py >clock.log
python3 -B val_score.py >validation.txt
shasum -a 256 -c replay.sha256
