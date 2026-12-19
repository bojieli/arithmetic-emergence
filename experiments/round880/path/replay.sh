#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
for k in law score bound calibrate late summary;do
 case "$k" in
 law) file=point;;
 calibrate) file=calibration;;
 *) file=$k;;
 esac
 "$py" "$k.py" >"$file.txt"
done
"$py" tables.py >tables.md
