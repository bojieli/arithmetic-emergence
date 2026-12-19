#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for s in 1 2 3;do
 amps='1 -1 .5 -.5'
 if [[ $s = 3 ]]; then amps='.5 -.5'; fi
 for tag in weak mixed pure;do "$P" -B delayed.py $tag 1 .04 2184 $s $amps & done
 wait
 if [[ $s != 3 ]]; then "$P" -B delayed.py empty 1 .04 2184 $s 1; fi
done
