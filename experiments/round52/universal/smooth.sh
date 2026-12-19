#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 smooth.py | ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae52pair.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >pair.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 pair.cu -o test; ./test' >smooth.txt
