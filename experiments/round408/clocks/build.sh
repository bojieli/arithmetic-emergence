#!/bin/bash
# usage: build.sh <dir> L1 L2 ...   (dir contains src files); builds ref540 + wide binaries for each physical length
set -e; cd "$1"; shift
for sp in 1 2; do
  cp profile$sp.bin . 2>/dev/null || true
done
/usr/local/cuda/bin/nvcc -arch=native -O3 ref408_s1.cu -o ref_s1_L540 &
for L in "$@"; do for sp in 1 2; do
  python3 build408.py core392_s$sp.cu w_s${sp}_L$L.cu wide
  /usr/local/cuda/bin/nvcc -arch=native -O3 -DPHYS=$L. w_s${sp}_L$L.cu -o w_s${sp}_L$L &
done; done
wait
