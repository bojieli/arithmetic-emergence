#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
COPYFILE_DISABLE=1 tar cf - follow.py follow.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export CUDA_VISIBLE_DEVICES=3 OPENBLAS_NUM_THREADS=1 END=1797229380 && python3 follow.py >later.log && python3 read.py long3 long4 long1 wide3 wide4 wide1 fine3 fine4 fine1 >later.txt"
ssh cloudml "cd '$d' && tar cf - long* wide* fine* later.*" |tar xf -
