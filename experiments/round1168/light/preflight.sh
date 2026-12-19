#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md transfer.cu plan reduce.py lane.sh check.py frozen.sha256 | mier-connect ssh cloudml3 -- 'set -eu; mkdir /tmp/r1168 /dev/shm/r1168; cd /tmp/r1168;tar xf -;sha256sum -c frozen.sha256;df -h . /dev/shm;nvidia-smi -i 2,3 --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;cd /dev/shm/r1168;for f in transfer plan lane.sh reduce.py; do ln -s /tmp/r1168/$f .;done;echo READY'
