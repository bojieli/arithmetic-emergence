#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c manifest.sha256
if [ "${PILOT:-0}" = 1 ];then python port.py;bash pilot.sh >pilot.txt;fi
if [ "${STATIC:-0}" = 1 ];then python predict.py >discrete.replay;fi
if [ "${REMOTE:-0}" = 1 ];then bash fetch.sh;fi
python compact.py >results.txt
python verify.py >verify.txt
python driftcheck.py >drift.txt
python fitcheck.py >fit.txt
python paths.py >paths.txt
python compare.py |tee compare.txt
