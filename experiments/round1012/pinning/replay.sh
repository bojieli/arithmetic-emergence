#!/bin/bash
set -eu
if [ "${1:-}" = full ]; then
  bash launch.sh
  bash calc.sh
  bash variants.sh
  bash refine.sh
fi
py=../../round408/clocks/.venv/bin/python
"$py" summary.py >scores.txt
"$py" estimate.py >result.txt
