#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for mesh in '1 .04' '.5 .04'; do
 set -- $mesh
 for s in 2 3;do
  T=$((528 + 552*s))
  for tag in weak mixed pure; do "$P" -B run.py $tag "$1" "$2" "$T" "$s" 0 1 -1 & done
  wait
  "$P" -B run.py empty "$1" "$2" "$T" "$s" 1
 done
done
