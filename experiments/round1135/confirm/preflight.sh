#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md tilt.cu tilt.h transfer.cu plan reduce.py lane.sh rebuilt.sha256 -C ../../round1115/cauchy rest.bin | mier-connect ssh cloudml3 -- 'set -eu; mkdir /tmp/r1135 /dev/shm/r1135; cd /tmp/r1135;tar xf -;sha256sum -c rebuilt.sha256;df -h . /dev/shm;nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 tilt.cu -o tilt;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;cd /dev/shm/r1135;for f in tilt transfer rest.bin plan lane.sh reduce.py; do ln -s /tmp/r1135/$f .;done;echo READY'
