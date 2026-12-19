#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then
 for file in launch extra refine notches finite validation; do bash "$file.sh"; done
fi
"$py" score.py >score.txt
"$py" fscore.py >finite.txt
"$py" diagnose.py >diagnose.txt
"$py" harmonic.py >harmonic.txt
"$py" verify.py >verify.txt
"$py" tables.py >tables.md
