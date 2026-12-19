#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
mkdir -p interp
"$py" - <<'PY'
from pathlib import Path
s=Path('high.py').read_text().replace('U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]','CubicSpline(np.arange(U.shape[-1])*.02,U,axis=-1)(np.minimum(r,400))').replace('high/','interp/')
Path('interp.py').write_text(s)
PY
pids=()
for tag in weak mixed pure;do
 "$py" interp.py "$tag" .25 .04 720 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
