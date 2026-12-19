#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
if [[ ${1:-} == full ]];then bash launch.sh; bash controls.sh; bash charge.sh;fi
"$py" measure.py >scores.txt
"$py" summary.py >summary.txt
"$py" lost.py >lost.txt
"$py" validate.py >validate.txt
