#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
sha256sum -c freeze.sha256
if test "${1:-}" = full;then
 mkdir -p data
 clang++ -O3 -mcpu=native -std=c++17 tilt.cpp -o tilt
 for k in 1 2; do for q in 1 2;do ./tilt "$k" "$q" >data/tilt${k}_${q}.bin; done; done
 "$py" run.py >run.log
fi
"$py" score.py >results.log
if test "${1:-}" = full; then bash tangent.sh; fi
"$py" predict.py >predict.log
