set -eu
for f in protocol bounds held raw;do shasum -a 256 -c "$f.sha256";done
python3 assess.py
python3 corners.py
shasum -a 256 -c raw.sha256
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json choose.py calc.py bound.py held.py "$work"
 (cd "$work";python3 -B bound.py;python3 -B held.py)
 python3 - "$work" <<'PY'
import json,sys
def check(a,b):
 if isinstance(a,dict):
  assert a.keys()==b.keys()
  for k in a:check(a[k],b[k])
 elif isinstance(a,list):
  assert len(a)==len(b)
  for x,y in zip(a,b):check(x,y)
 elif isinstance(a,float):assert abs(a-b)<1.e-7,(a,b)
 else:assert a==b
for f in ('bounds.json','held.json'):check(json.load(open(f)),json.load(open(sys.argv[1]+'/'+f)))
PY
fi
