#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for tag in weak mixed pure;do
 for spec in '.5 .04 720' '.5 .0625 1520';do
  "$py" high.py "$tag" $spec & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
