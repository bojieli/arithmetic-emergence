#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
if [ "${STATIC:-0}" = 1 ];then
 python decompose.py >decompose.txt
 python third.py >third.txt
 python more.py >more.txt
 python oddcheck.py >oddcheck.txt
fi
python thirdsource.py >thirdsource.txt
python universal.py >universal.txt
python source.py >source.txt
python analyze.py >analyze.txt
python swapcheck.py >swapcheck.txt
python tracks.py >tracks.txt
python oddweak.py >oddweak.txt
