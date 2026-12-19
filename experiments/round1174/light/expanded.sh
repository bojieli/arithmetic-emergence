#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - expanded.py -C readings k2heavy.npz |mier-connect ssh cloudml -- 'set -eu;cd /dev/shm/r1174path;tar xf -;ln -sf /dev/shm/r1174/heavy.bin heavy.bin;OPENBLAS_NUM_THREADS=1 python3 expanded.py' |tee expanded.log
