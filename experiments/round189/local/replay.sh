#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 frozen.sha256 extension.sha256 transfer.sha256
python3 -B predict.py >fit.log
python3 -B longer.py >long.log
shasum -a 256 -c frozen.sha256 extension.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 -B acquire.py >progress.log
 python3 -B fresh.py >ext.log
fi
python3 -B score.py >summary.txt
python3 -B longscore.py >longsummary.txt
python3 -B audit.py >audit.log
python3 -B transfer.py "$@" >transfer.log
shasum -a 256 -c replay.sha256
