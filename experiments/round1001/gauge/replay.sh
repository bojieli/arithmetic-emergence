#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
if [[ ${1:-} == full ]];then
 bash launch.sh
 "$py" coord.py
 bash coordinate.sh
fi
for cmd in inspectwalk scores summary axial validate coordscore verifycoord;do
 "$py" "$cmd.py" >"$cmd.txt"
done
