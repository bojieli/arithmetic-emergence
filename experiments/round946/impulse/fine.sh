#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for tag in weak mixed pure;do
 "$py" high.py "$tag" 1 .04 720 & pids+=("$!")
 "$py" high.py "$tag" .25 .04 720 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
