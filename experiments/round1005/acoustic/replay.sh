#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
if [[ ${1:-} == full ]];then bash launch.sh;fi
"$py" cuts.py >cuts.txt
/usr/bin/time -l "$py" impulse.py >impulse.txt 2>impulse.time
"$py" verify.py >checks.txt
