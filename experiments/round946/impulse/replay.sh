#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then
 for task in launch high odd grid fine interp;do bash "$task.sh";done
fi
"$py" score.py >scores.txt
"$py" supplemental.py >extra.txt
"$py" interpolation.py >interp.txt
"$py" compare.py >compare.txt
shasum -a 256 -c freeze.sha256
shasum -a 256 -c high.sha256
