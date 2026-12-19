set -eu
for f in protocol forecast acq measure raw;do shasum -a 256 -c "$f.sha256";done
python3 permutation.py
python3 summary.py
shasum -a 256 -c raw.sha256
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.bin "$work/"*.py "$work/"*.cpp "$work/"*.sh;rmdir "$work"' EXIT
 cp *.py parent.cpp run.sh *.json legacy.bin "$work"
 (cd "$work";python3 forecast.py;python3 build.py;sh run.sh;python3 measure.py;python3 summary.py)
 python3 - "$work" <<'PY'
import json,sys
def get(f):
 s=json.load(open(f))
 return [(q['main']['target'],q['main']['fp'],q['main']['abstain']) for v in s.values() for rows in v.values() for q in rows]
assert get('scores.json')==get(sys.argv[1]+'/scores.json')
PY
fi
