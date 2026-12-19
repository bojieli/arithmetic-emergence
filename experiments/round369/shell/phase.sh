#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
COPYFILE_DISABLE=1 tar cf - phase.py phase.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export CUDA_VISIBLE_DEVICES=3 OPENBLAS_NUM_THREADS=1 END=1797229380 && python3 phase.py >phase.log && python3 read.py \$(ls pattern*.txt|sed 's/.txt//') >phase.txt"
ssh cloudml "cd '$d' && tar cf - pattern* phase.txt phase.log phase.cu" |tar xf -
