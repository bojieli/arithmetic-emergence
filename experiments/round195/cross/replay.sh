#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
shasum -a 256 -c late.sha256
python3 -B predict.py >fit.log
python3 -B prepare.py >prepare.log
python3 -B shorten.py >short.log
shasum -a 256 -c protocol.sha256 short.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 -B run.py >progress.log
 python3 -B late.py >latestage.log
fi
python3 -B score.py >summary.txt
python3 -B latescore.py >latesummary.txt
python3 -B audit.py >audit.log
shasum -a 256 -c replay.sha256
