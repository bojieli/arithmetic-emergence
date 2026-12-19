#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
for grid in '.5 .02 720' '.24 .04 720'; do
 pids=()
 for tag in weak mixed pure; do
  "$py" run.py "$tag" $grid & pids+=("$!")
 done
 for p in "${pids[@]}"; do wait "$p"; done
done
