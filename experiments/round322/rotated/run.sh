set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
import json
a=json.loads(Path('../../round308/angle/results.json').read_text())
Path('observations.json').write_text(json.dumps(a['rows'],indent=2)+'\n')
PY
python3 -B analyze.py
shasum -a 256 observations.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
