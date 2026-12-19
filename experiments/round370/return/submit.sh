#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=$1;gpu=$2;exe=$3;shift 3
d=$(ssh "$host" 'mktemp -d /tmp/period370.XXXXXXXX')
echo "$host $gpu $d"
COPYFILE_DISABLE=1 tar cf - "$exe.cu" prepare.py launch.py protocol.md |ssh "$host" "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu END=1797229380 && python3 prepare.py && /usr/local/cuda/bin/nvcc -O3 -arch=native $exe.cu -o $exe && python3 launch.py $* >log"
ssh "$host" "cd '$d' && tar cf - *.txt *.json" |tar xf -
