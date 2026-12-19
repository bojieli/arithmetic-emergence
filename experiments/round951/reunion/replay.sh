#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]]; then bash launch.sh; bash controls.sh;fi
"$py" score.py > replay.txt
diff -u forecast.txt replay.txt
"$py" check.py >check.txt
shasum -a 256 -c freeze.sha256
