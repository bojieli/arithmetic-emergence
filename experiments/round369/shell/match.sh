#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
ssh cloudml "cd '$d' && cat >matched.py && export CUDA_VISIBLE_DEVICES=3 OPENBLAS_NUM_THREADS=1 END=1797229380 && python3 matched.py >match.log" <matched.py
ssh cloudml "cd '$d' && tar cf - equal* match.log" |tar xf -
cat match.log
