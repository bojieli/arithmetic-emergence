#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
lane(){
 local D=$1 h=$2 dt=$3 code=$4 cut=$5
 "$py" run.py "$h" "$dt" "$D" "$code" "$cut" 0 -10
 "$py" run.py "$h" "$dt" "$D" "$code" "$cut" 0 48
}
pids=()
for D in 200 240 300;do
 for opt in '0 0' '3 80';do lane "$D" 2 .125 $opt & pids+=("$!");done
done
for id in "${pids[@]}";do wait "$id";done
pids=()
for opt in '0 0' '3 80' '3 0';do lane 200 1 .0625 $opt & pids+=("$!");done
for id in "${pids[@]}";do wait "$id";done
