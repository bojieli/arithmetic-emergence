#!/bin/bash
set -eu
cd "$(dirname "$0")"
cat modes.cu "$1" | ssh -o BatchMode=yes -o ConnectTimeout=10 cloudml "set -eu; export CUDA_VISIBLE_DEVICES=1; wd=\$(mktemp -d /tmp/clock47.XXXXXXXX); trap 'rm -rf -- \"\$wd\"' EXIT; cd \"\$wd\"; head -c $(wc -c < modes.cu | tr -d ' ') > modes.cu; cat > cases; /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=native --fmad=false modes.cu -o clock; ./clock < cases"
