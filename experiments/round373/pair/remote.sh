#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
gpu=$1;shift
d=$(ssh cloudml2 'mktemp -d /tmp/inertia371.XXXXXXXX');echo "$d"
COPYFILE_DISABLE=1 tar cf - motion.cu profile.py baseline.py launch.py variant.py protocol.md run.py |ssh cloudml2 "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu END=1797229380 && python3 profile.py >profiles && python3 variant.py && /usr/local/cuda/bin/nvcc -arch=native -O3 vary.cu -o vary && python3 launch.py $* >log 2>&1"
ssh cloudml2 "cd '$d' && tar czf - t*.dat t*.json vary.cu" |tar xzf -
