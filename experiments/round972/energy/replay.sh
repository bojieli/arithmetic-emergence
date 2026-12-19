#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
if [[ ${1:-} == full ]];then bash launch.sh; bash refine.sh; bash flux.sh; fi
"$py" measure.py >scores.txt
"$py" compare.py >compare.txt
"$py" balance.py >balance.txt
