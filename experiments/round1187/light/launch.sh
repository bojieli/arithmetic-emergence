#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - k1.cu lane.sh preflight.sh protocol.md plan frozen.sha256 |mier-connect ssh cloudml2 -- 'set -eu;mkdir /dev/shm/r1187/light;cd /dev/shm/r1187/light;export TMPDIR=$PWD;tar xf -;sha256sum -c frozen.sha256;bash preflight.sh 1;/usr/local/cuda/bin/nvcc --version;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 k1.cu -o evolve;sha256sum evolve;nohup bash lane.sh $(cat plan) </dev/null >axial.log 2>&1 & echo "1 axial $!" >pids;cat pids'
