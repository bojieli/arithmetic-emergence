set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from direct import *
a=json.loads(Path('observations.json').read_text())
b=[direct(*args) for args in controls()]
assert len(a)==len(b)==192
err=max(abs(x-y) for x,y in zip(a,b))
assert err<1e-6
print('Direct site replay maximum length difference',err)
PY
