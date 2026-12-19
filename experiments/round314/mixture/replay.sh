set -eu
for f in protocol raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
shasum -a 256 -c raw.sha256
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json held.json solutions.json calc.py choose.py grid.py solve.py validate.py score.py "$work"
 (cd "$work";python3 -B validate.py;python3 -B solve.py;python3 -B validate.py;python3 -B score.py)
fi
