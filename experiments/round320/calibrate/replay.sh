set -eu
for f in protocol raw;do shasum -a 256 -c "$f.sha256";done
python3 moments.py
python3 score.py
shasum -a 256 -c raw.sha256
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json refined.json design.json calc.py choose.py solve.py design.py cross.py test.py noise.py score.py "$work"
 (cd "$work";python3 -B test.py;python3 -B noise.py;python3 -B score.py)
fi
