#!/bin/bash
set -euo pipefail
fetch(){
 tar cf - score.py forecast.txt compact.py drift.py localfit.py reduce.py |mier-connect ssh "$1" -- "set -e;cd /public-tools/r717;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 reduce.py $2_.05.raw $3;tar cf - *.npz *.sha" |tar xf -
}
fetch cloudml3 d '' &
p=$!
fetch cloudml4 c /public-tools/r714/c_.05.raw &
q=$!
mier-connect ssh cloudml4 -- 'cd /public-tools/r714;python3 -c "import hashlib,numpy as np;print(hashlib.sha256(np.memmap(\"d_.05.raw\",dtype=complex,mode=\"r\",shape=(50000,148))[:,3].tobytes()).hexdigest())"' >base_d_.05.sha
wait "$p"
wait "$q"
