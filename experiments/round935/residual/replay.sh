#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]]; then
 for task in launch refine charged local;do bash "$task.sh";done
fi
"$py" score.py >scores.txt
"$py" assess.py >assess.txt
