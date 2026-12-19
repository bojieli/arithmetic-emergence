#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c manifest.sha256
if [ "${PREPARE:-0}" = 1 ];then python prepare.py >prepare.txt;fi
if [ "${REMOTE:-0}" = 1 ];then bash fetch.sh;for key in d b c;do ROUND=714 bash local.sh "4:$key";done;fi
python compact.py >results.txt
python verify.py >verify.txt
python driftcheck.py >drift.txt
python compare.py >compare.txt
python fitcheck.py >fit.txt
cat verify.txt
grep -F ' 200000 ' compare.txt || true
