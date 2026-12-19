#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for r in 1185 1187; do
 host=cloudml; [[ $r == 1187 ]] && host=cloudml2
 out=observed/$r/readings
 mkdir -p "$out"
 sed -e 's/;dest.mkdir(exist_ok=True)//' -e 's/n-36:n+37/n-36:n+37/' -e "s@dest/(sys.argv\[2\]+tag+'.npz')@sys.stdout.buffer@" ../../round1182/light/readpath.py | mier-connect ssh "$host" -- "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 - /dev/shm/r$r k2 0.6666666666666666 heavy" > "$out/k2heavy.npz"
 python -c "import numpy as np;d=np.load('$out/k2heavy.npz');print(d['budget'],d['slack'],d['width'])"
done
