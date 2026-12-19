#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for tag in mixed weak pure;do
 "$py" finite.py 1 1 "$tag" 2 .125 6080 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
