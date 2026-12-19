#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for i in 0 1 2;do
 pids=()
 for tag in weak mixed pure;do "$P" -B shell.py "$tag" 1 .04 2184 "$i" 1 -1 & pids+=($!); done
 for p in "${pids[@]}";do wait "$p";done
done
