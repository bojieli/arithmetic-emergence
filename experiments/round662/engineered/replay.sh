#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
if [ "${STATIC:-0}" = 1 ];then
 python solve.py >solve.txt
 python sensitivity.py >sensitivity.txt
fi
echo 'bea4564fcf2140575846bc3f7b686bf1401dd091809681267f3794c4fe8d80de  forecast.txt'|shasum -a 256 -c -
python prepare.py | cmp - forecast.txt
python sensitivitycheck.py >sensitivitycheck.txt
