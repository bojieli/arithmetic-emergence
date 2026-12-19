#!/bin/bash
set -eu
cd "$(dirname "$0")"
cat "$1" "$2" | ssh -o BatchMode=yes -o ConnectTimeout=10 cloudml "set -eu; export CUDA_VISIBLE_DEVICES=1; wd=\$(mktemp -d /tmp/stability49.XXXXXXXX); trap 'rm -rf -- \"\$wd\"' EXIT; cd \"\$wd\"; head -c $(wc -c < "$1" | tr -d ' ') > clock.cu; cat > cases; /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=native --fmad=false clock.cu -o clock; ./clock < cases"
