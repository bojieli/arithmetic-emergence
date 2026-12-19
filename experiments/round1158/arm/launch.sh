#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - k2.cu lane.sh preflight.sh protocol.md plan frozen.sha256 |mier-connect ssh cloudml3 -- 'set -eu;mkdir /dev/shm/r1158;cd /dev/shm/r1158;export TMPDIR=$PWD;tar xf -;sha256sum -c frozen.sha256;bash preflight.sh 0;/usr/local/cuda/bin/nvcc --version;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 k2.cu -o evolve;sha256sum evolve;nohup bash lane.sh $(cat plan) </dev/null >k2.log 2>&1 & echo "0 k2 $!" >pids;cat pids'
