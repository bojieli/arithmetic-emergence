#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 finite.py | ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae56scaling.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >probe.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 probe.cu -o test; echo "0.00031936874389648445 0.0010476043701171875 0.00345445556640625 0.011459204101562502" | tr " " "\n" | ./test' >finite.txt
