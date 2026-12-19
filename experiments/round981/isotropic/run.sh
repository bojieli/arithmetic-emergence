#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for mesh in '.5 .04' '1 .04' '1 .0625'; do
 set -- $mesh
 amps='0 1 -1'
 if [[ $1 = .5 ]]; then amps='0 1 -1 .5 -.5'; fi
 for tag in weak mixed pure; do "$P" -B run.py $tag "$1" "$2" 1080 $amps & done
 wait
 "$P" -B run.py empty "$1" "$2" 1080 1
done
