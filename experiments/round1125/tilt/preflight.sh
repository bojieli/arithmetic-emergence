#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md tilt.cu tilt.h plan reduce.py lane.sh freeze.sha256 -C ../../round1115/cauchy rest.bin | mier-connect ssh cloudml3 -- 'set -eu; mkdir /tmp/r1125 /dev/shm/r1125; cd /tmp/r1125;tar xf -;sha256sum -c freeze.sha256;df -h . /dev/shm;nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 tilt.cu -o tilt;cd /dev/shm/r1125;for f in tilt rest.bin plan lane.sh reduce.py; do ln -s /tmp/r1125/$f .;done;echo READY'
