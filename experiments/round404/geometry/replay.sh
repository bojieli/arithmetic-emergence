#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python3 check.py > results.txt
python3 pair.py ref 64 .025 > pair.txt
python3 pair.py ref 128 .0125 >>pair.txt
: >live.txt
for h in 1 .5 .25 .125 .0625;do
 for dt in .025 .0125;do python3 live.py "$h" "$dt" >>live.txt;done
 for dt in .00625 .003125;do python3 live.py "$h" "$dt" >/dev/null;done
done
python3 pair.py score >>pair.txt
python3 pair.py ref 256 .00625 >fine.txt
python3 -c 'import numpy as np;print(np.sqrt(np.mean((np.load("ref256.npy")[::2]-np.load("ref128.npy"))**2)))' >>fine.txt
