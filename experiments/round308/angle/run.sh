set -eu
cd "$(dirname "$0")"
python3 -B adjoint.py
python3 -B launch.py 0 1
python3 -B analyze.py >/dev/null
python3 -B - <<'PY'
import json
d=json.load(open('results.json'))['checks']['axial']
for k in ('full','blend'):assert d[k]['n']==4 and d[k]['maximum']<1e-7
print('Verified collinear correspondence',d)
PY
python3 -B launch.py
python3 -B analyze.py
shasum -a 256 coefficient*.bin >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
