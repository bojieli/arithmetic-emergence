#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-python3}
run(){
 local law=$1 mode=$2 h=$3 dt=$4 fixed=$5 t=$6
 local out=${law}_${mode}_${h}_${fixed}_${t}
 test ! -e "$out.txt"
 "$py" init.py "$law" "$mode" "$h" 2 "$t" 1 "$fixed" | ./move "$h" 2 "$dt" "$t" 2>"$out.log" | "$py" reduce.py "$h" "$t" "$out" >"$out.tmp"
 test "$(wc -l <"$out.tmp")" -eq "$((t+1))"
 test "$(grep -c '^moment' "$out.log")" -eq $((1+(t+59)/60))
 mv "$out.tmp" "$out.txt"
}
run "$@"
