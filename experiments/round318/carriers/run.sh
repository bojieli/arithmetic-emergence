set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
import json
a=json.loads(Path('../../round300/counter/corrected_results.json').read_text())
b=json.loads(Path('../../round306/refined/results.json').read_text())
Path('observations.json').write_text(json.dumps(a['rows']+b['rows'],indent=2)+'\n')
PY
python3 -B analyze.py
shasum -a 256 observations.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
