#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then bash launch.sh;fi
for file in estimate controls delay demod source replace transfer evaluate;do
 name=$file
 if [[ $file == estimate ]]; then name=est;fi
 "$py" "$file.py" >"$name.txt"
done
shasum -a 256 -c freeze.sha256
