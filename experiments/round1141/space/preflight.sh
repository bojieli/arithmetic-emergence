#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md axial.cu plan reduce.py lane.sh frozen.sha256 | mier-connect ssh cloudml3 -- 'set -eu; mkdir /tmp/r1141 /dev/shm/r1141; cd /tmp/r1141;tar xf -;sha256sum -c frozen.sha256;df -h . /dev/shm;nvidia-smi -i 5,7 --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 axial.cu -o axial;cd /dev/shm/r1141;for f in axial plan lane.sh reduce.py; do ln -s /tmp/r1141/$f .;done;echo READY'
