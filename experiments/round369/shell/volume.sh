#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
COPYFILE_DISABLE=1 tar cf - volume.py volume.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export CUDA_VISIBLE_DEVICES=3 OPENBLAS_NUM_THREADS=1 END=1797229380 && python3 volume.py >volume.log && python3 read.py vol400_3 vol400_4 vol400_1 vol500_3 vol500_4 >volume.txt"
ssh cloudml "cd '$d' && tar cf - vol[45]* volume.txt volume.log" |tar xf -
