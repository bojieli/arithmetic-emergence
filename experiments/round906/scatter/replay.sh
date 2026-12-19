#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]]; then
 for f in launch refine charged mask halo shared born nohalo outer;do bash "$f.sh";done
fi
"$py" score.py >refine.txt
for p in charged local sub shared born nohalo outer;do
 "$py" -c 'import sys;exec(open("score.py").read().replace("forecast*.npz",sys.argv[1]+"*.npz"))' "$p" >"$p.txt"
done
"$py" compare.py > compare.txt
"$py" verify.py > verify.txt
