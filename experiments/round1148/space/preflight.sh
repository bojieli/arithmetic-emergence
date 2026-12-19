#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md overtone.cu plan reduce.py lane.sh check.py frozen.sha256 | mier-connect ssh cloudml3 -- 'set -eu; mkdir -p /tmp/r1148 /dev/shm/r1148; cd /tmp/r1148;tar xf -;sha256sum -c frozen.sha256;df -h . /dev/shm;nvidia-smi -i 0,2,3 --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 overtone.cu -o overtone;cd /dev/shm/r1148;for f in overtone plan lane.sh reduce.py; do ln -s /tmp/r1148/$f .;done;echo READY'
