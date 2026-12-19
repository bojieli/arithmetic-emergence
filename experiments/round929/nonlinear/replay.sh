#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then
 for task in launch recv check;do bash "$task.sh";done
fi
"$py" score.py >source.txt
"$py" final.py >final.txt
"$py" small.py >small.txt
