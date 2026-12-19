#!/bin/sh
set -eu
cd "$(dirname "$0")"
ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae53response.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >drive.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 drive.cu -o test; ./test 1; ./test 2; ./test 3' <drive.cu >controls.txt
