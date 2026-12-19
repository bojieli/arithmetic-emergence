#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
pids=()
for tag in weak mixed pure;do "$P" -B shell.py "$tag" 1 .04 2184 1 0 1 -1 .5 -.5 & pids+=("$!");done
for id in "${pids[@]}";do wait "$id";done
