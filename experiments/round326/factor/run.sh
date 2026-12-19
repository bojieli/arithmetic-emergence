set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
import json
obs={}
for k,f in [('axial','300/counter/corrected_results'),('refined','306/refined/results'),('oblique','308/angle/results')]:
 p=Path('../../round'+f+'.json')
 obs[k]=json.loads(p.read_text())['raw'] if p.exists() else {}
Path('observations.json').write_text(json.dumps(obs,indent=2)+'\n')
PY
python3 -B analyze.py
shasum -a 256 observations.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
