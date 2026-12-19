#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - full.cu protocol.md inputs.bin frozen.sha256 prepare.py | mier-connect ssh cloudml2 -- 'set -eu;mkdir /dev/shm/r1177;cd /dev/shm/r1177;export TMPDIR=$PWD;tar xf -;sha256sum -c frozen.sha256;df -h .;nvidia-smi -i 1,2 --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 full.cu -o full;for g in 1 2;do test -z "$(nvidia-smi -i "$g" --query-compute-apps=pid --format=csv,noheader)";test "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50;done;for g in 1 2; do nohup env CUDA_VISIBLE_DEVICES=$g ./full $((g-1)) </dev/null >"$g.csv" 2>"$g.log" & echo "$g $!" >>pids;done;cat pids'
