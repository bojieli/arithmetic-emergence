#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md transfer.cu plan reduce.py lane.sh check.py frozen.sha256 | mier-connect ssh cloudml -- 'set -eu;test -f /dev/shm/r1165/rest.bin;mkdir /dev/shm/r1172f; cd /dev/shm/r1172f;export TMPDIR=$PWD;tar xf -;sha256sum -c frozen.sha256;df -h /dev/shm;nvidia-smi -i 1 --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;echo READY'
