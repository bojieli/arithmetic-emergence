#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md axial.cu plan reduce.py lane.sh frozen.sha256 | mier-connect ssh cloudml2 -- 'set -eu; mkdir /dev/shm/r1139; cd /dev/shm/r1139;export TMPDIR=/dev/shm/r1139;tar xf -;sha256sum -c frozen.sha256;df -h . /dev/shm;nvidia-smi -i 0 --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 axial.cu -o axial;echo READY'
