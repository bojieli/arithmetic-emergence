#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md rest.md rest.plan queue.sh overtone.cu lane.sh preflight.sh rest.sha256 | mier-connect ssh cloudml2 -- 'set -eu;mkdir /dev/shm/r1149;cd /dev/shm/r1149;export TMPDIR=$PWD;tar xf -;sha256sum -c rest.sha256;test ! -e rest.pids;df -h .;nvidia-smi -i 0 --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 overtone.cu -o overtone;nohup bash queue.sh </dev/null >rest.log 2>&1 & echo "0 rest $!" >rest.pids;cat rest.pids'
