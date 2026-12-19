set -eu
for k in protocol code results;do shasum -a 256 -c "$k.sha256";done
python3 check.py
if [ "${CERTIFY:-0}" = 1 ];then
 python3 certify.py
 python3 - <<'PY'
from design import *
r=json.loads(Path('ranks.json').read_text())
for d in (1,2,3):
 seq=roots(520*d)
 for row in r[str(d)]:
  p,z=next(seq)
  assert (p,z)==(row['p'],row['z'])
  q=system(d,p,z)
  assert {tag:[rank(m[:-1],p),rank(m,p)] for tag,_,m in layouts(d,q) if tag.startswith('both')}==row['ranks']
PY
 shasum -a 256 -c results.sha256
fi
if [ "${FINITE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.json;rmdir "$t"' EXIT
 cp *.py selected.json earlier.json "$t"
 (cd "$t" && python3 -B finite.py)
 python3 check.py "$t/results.json"
fi
