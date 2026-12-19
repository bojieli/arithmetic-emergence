set -eu
for f in protocol refined held raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp rules.json choose.py calc.py solve.py refine.py heldout.py score.py "$work"
 (cd "$work";python3 -B solve.py;python3 -B refine.py;python3 -B heldout.py;python3 -B score.py)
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
for f in ('witness.json','refined.json','held.json'):check(json.load(open(f)),json.load(open(sys.argv[1]+'/'+f)))
PY
fi
