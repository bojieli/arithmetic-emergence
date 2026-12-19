#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-python3}
law=$1; h=$2; dt=$3; dr=$4; T=$5
f=${law}_${h}_${dr}_${T}
test ! -e "$f.bin"
"$py" init.py "$law" iso "$h" "$dr" "$T" | ./move "$h" "$dr" "$dt" "$T" > "$f.tmp"
"$py" -c 'import numpy as np,sys
with open(sys.argv[1],"rb") as f:
 nr,nz,T,S,K,n=np.fromfile(f,"i",6)
 a=np.fromfile(f,"d")
 assert n==21 and T==int(sys.argv[2]) and a.size==42*(1+T*S//K) and np.isfinite(a).all() and not a[:42].any()' "$f.tmp" "$T"
mv "$f.tmp" "$f.bin"
