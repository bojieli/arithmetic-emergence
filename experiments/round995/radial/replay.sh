#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [[ ${1:-} == full ]];then bash launch.sh;bash controls.sh;bash surface.sh;bash extra.sh;fi
for f in analysis summary partition check;do
 ../../round408/clocks/.venv/bin/python "$f.py" >"$f.txt"
done
