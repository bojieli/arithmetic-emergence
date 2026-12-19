#!/bin/bash
set -eu
cd "$(dirname "$0")"
cat follow.cu "$1" | ssh -o BatchMode=yes -o ConnectTimeout=10 cloudml "set -eu; export CUDA_VISIBLE_DEVICES=1; wd=\$(mktemp -d /tmp/clock47.XXXXXXXX); trap 'rm -rf -- \"\$wd\"' EXIT; cd \"\$wd\"; head -c $(wc -c < follow.cu | tr -d ' ') > follow.cu; cat > cases; /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=native --fmad=false follow.cu -o clock; ./clock < cases"
