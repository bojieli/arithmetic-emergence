#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
echo 'b55b37619ccda6e95b5274d98684e36460fb2d6c055fe23efe79c67d65c4a8bc  forecast.txt' | shasum -a 256 -c -
if [ "${PREPARE:-0}" = 1 ];then python prepare.py >prepare.txt;fi
if [ "${PILOT:-0}" = 1 ];then
 clang++ -x c++ -std=c++17 -O3 run.cu -o cpu
 ./cpu .1 20000 2 hi2_.1.raw <hi2.bin
 python score.py hi2_.1.raw >pilot.txt
fi
python test.py >test.txt
python compact.py >compact.txt
cat compact.txt
