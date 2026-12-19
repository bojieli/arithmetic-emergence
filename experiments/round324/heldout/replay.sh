set -eu
for f in protocol score raw;do shasum -a 256 -c "$f.sha256";done
python3 summary.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.bin "$work/"*.py "$work/"*.cpp "$work/"*.sh;rmdir "$work"' EXIT
 cp *.py parent.cpp run.sh *.json "$work"
 (cd "$work";python3 build.py;sh run.sh;python3 score.py;python3 summary.py)
 python3 - "$work" <<'PY'
import json,sys
def read(f):
 q=json.load(open(f))
 return [[(r['blind'],r['center']) for r in z] for z in q.values()]
assert read('scores.json')==read(sys.argv[1]+'/scores.json')
PY
fi
