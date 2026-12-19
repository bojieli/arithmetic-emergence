#!/bin/sh
set -eu
cd "$(dirname "$0")"
ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae47collective.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >run.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 run.cu -o bench; for num in 69120 691200 2073600 20736000 34560000 62208000; do for seed in 1 2 3; do ./bench 240 "$num" "$seed" 96; done; done; for seed in 1 2 3; do ./bench 160 2048000 "$seed" 512; done; ./bench 380 27436000 1 128; ./bench 40 0 1 48; ./bench 40 320000 1 48' <run.cu >follow.txt
