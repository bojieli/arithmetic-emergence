#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for R in 24 80;do
 "$py" run.py 2 .125 200 0 0 0 "$R" & pids+=("$!")
 "$py" run.py 1 .0625 200 0 0 0 "$R" & pids+=("$!")
done
for model in 1 2;do
 "$py" control.py 1 .125 200 0 0 0 24 "$model" & pids+=("$!")
done
for R in 24 80;do
 "$py" run.py 1 .125 200 3 0 0 "$R" > /dev/null & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
