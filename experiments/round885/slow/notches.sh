#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
pids=()
for dt in .125 .0625; do
 h=2
 if [[ $dt == .0625 ]]; then h=4; fi
 "$py" run.py 96 weak "$h" "$dt" 23180 30000 & pids+=("$!")
done
"$py" run.py 14.45 weak 4 .125 11800 30000 & pids+=("$!")
"$py" run.py 5.866666666666666 mixed 4 .125 11800 30000 & pids+=("$!")
"$py" run.py 6.05 pure 4 .125 11800 30000 & pids+=("$!")
for id in "${pids[@]}";do wait "$id";done
