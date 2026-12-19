#!/bin/sh
set -eu
cd "$(dirname "$0")"
ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae47collective.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >run.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 run.cu -o bench; for seed in 101 201 301 102 202 302 103 203 303; do ./bench 240 6912000 "$seed" 96; done; for seed in 101 201 301; do ./bench 320 16384000 "$seed" 96; done' <run.cu >groups.txt
