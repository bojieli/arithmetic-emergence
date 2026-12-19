#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
sed -e "s/'mixed'/'pure'/" -e "s/f'mask{/f'pure{/" run.py >pure.py
pids=()
for R in -10 24 48 80;do
 "$py" pure.py 1 .125 200 0 0 0 "$R" & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
sed 's/mask/pure/g;s/results.csv/pure.csv/' scores.py >pscores.py
"$py" pscores.py >pure.txt
