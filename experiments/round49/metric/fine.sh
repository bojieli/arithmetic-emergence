#!/bin/sh
set -eu
cd "$(dirname "$0")"
ssh -o BatchMode=yes -o ConnectTimeout=8 cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d /tmp/ae49metric.XXXXXXXX); trap '\''rm -rf -- "$d"'\'' EXIT; cd "$d"; cat >metric.cu; /usr/local/cuda/bin/nvcc -O3 --fmad=false -std=c++17 -arch=sm_90 metric.cu -o test; for dt in .1 .05 .025 .0125 .00625; do ./test 60 60 "$dt" 1 2 0 5; done; for h in .5 .25 .125; do ./test 60 60 .025 "$h" 2 0 5; done; ./test 100 100 .025 .25 2 0 5' <metric.cu | gzip -c >fine.txt.gz
