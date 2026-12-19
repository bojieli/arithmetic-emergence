#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
r=$1;k=$2
if [[ ! -s $r-$k.npz ]];then if [[ $r = 1187 ]];then bash extract7.sh "$r" "$k";else bash extract.sh "$r" "$k";fi;fi
shasum -a 256 "$r-$k.npz" > "$r-$k.sha256"
python -B results.py "$r" "$k" >"$r-$k.log"
python -B early.py "$r" "$k" >>"$r-$k.log"
python -B slices.py "$r" "$k" >>"$r-$k.log"
head -2 "$r-$k.log"
