#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for D in 200 240 300;do
 "$py" run.py 1 .0625 "$D" & pids+=("$!")
done
"$py" run.py .5 .0625 200 & pids+=("$!")
"$py" run.py 1 .03125 200 & pids+=("$!")
for id in "${pids[@]}";do wait "$id";done
"$py" score.py >refine.txt
