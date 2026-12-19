set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
from pathlib import Path
import hashlib
for key in ('prospective.sha256','local.sha256'):
 for row in Path(key).read_text().splitlines():
  h,name=row.split(maxsplit=1)
  assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h,name
PY
python3 -B direct.py
