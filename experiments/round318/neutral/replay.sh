set -eu
for f in protocol design raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json refined.json calc.py choose.py solve.py design.py cross.py score.py "$work"
 (cd "$work";python3 -B design.py;python3 -B cross.py;python3 -B score.py)
fi
