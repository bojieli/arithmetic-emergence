set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 -B stride.py
python3 -B - <<'PY'
import json
z=json.load(open('results.json'))
assert len(z)==6 and sum(x['count']for x in z)==7048
for x in z:
 assert x['count']==x['s']**3-1 and x['minimum']>0 and x['div']<1e-9
 if x['n']==512:assert x['error']<2e-5
 for r,v in zip([3,5,15],x['max_after']):
  assert (v<1e-12 if r%x['s']==0 else v>.1)
PY
