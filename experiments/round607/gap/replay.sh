#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 search.py >search.txt
python3 hull.py >hull.txt
python3 simulate.py >result.txt
python3 open_run.py >open.txt
cat result.txt open.txt
