#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=${1:-cloudml4}
tar cf - score.py forecast.txt compact.py drift.py |mier-connect ssh "$host" -- 'set -e;cd /public-tools/r714;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; for p in ?_.05.raw;do if [ "$(wc -c < "$p")" -eq 118400000 ];then python3 score.py "$p";python3 drift.py "${p%.raw}.npz";fi; done;tar cf - *.npz' |tar xf -
