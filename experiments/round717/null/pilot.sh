#!/bin/bash
set -eu
clang++ -x c++ -std=c++17 -O3 run.cu -o cpu
clang++ -x c++ -std=c++17 -O3 ../../round714/matched/run.cu -o base
for file in base cpu;do ./"$file" .05 200 1 "$file.raw" <../../round714/matched/d.bin;done
python - <<'PY'
import numpy as np
a,b=[np.fromfile(f+'.raw',complex).reshape(-1,148) for f in ('base','cpu')]
print('max carrier change',np.max(abs(a[:,3]-b[:,3])),'uniform change from',np.max(abs(a[:,52:56])),'to',np.max(abs(b[:,52:56])),'bound',np.max(abs(a[:,1:3]-b[:,1:3])))
assert np.array_equal(a[:,3],b[:,3])
PY
