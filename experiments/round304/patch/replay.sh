set -eu
for f in protocol original patch test raw;do shasum -a 256 -c "$f.sha256";done
python3 choose.py
python3 score.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json choose.py calc.py test.py "$work"
 (cd "$work";python3 -B calc.py;python3 -B test.py)
 python3 - "$work" <<'PY'
import json,sys
def check(a,b):
 if isinstance(a,dict):
  assert a.keys()==b.keys()
  for k in a:check(a[k],b[k])
 elif isinstance(a,list):
  assert len(a)==len(b)
  for x,y in zip(a,b):check(x,y)
 elif isinstance(a,float):assert abs(a-b)<1.e-7
 else:assert a==b
for f in ('patch.json','results.json'):check(json.load(open(f)),json.load(open(sys.argv[1]+'/'+f)))
PY
fi
for f in original raw;do shasum -a 256 -c "$f.sha256";done
