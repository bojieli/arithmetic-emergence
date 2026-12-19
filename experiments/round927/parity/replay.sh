#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then
 for task in launch refine extra pure radius;do bash "$task.sh";done
fi
"$py" scores.py >scores.txt
"$py" pscores.py |sed '1s/pure code/mask code/;1s/unpureed pureed/unmasked masked/;1s/W M /W P /' >pure.txt
sed -i '' '1s/pure,code/mask,code/;1s/unpureed,pureed/unmasked,masked/;1s/W,M,/W,P,/' pure.csv
"$py" compare.py >compare.txt
