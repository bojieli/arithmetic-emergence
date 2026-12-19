#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B simulate.py p tail .0625
"$P" -B - <<'PY'
import numpy as np
a=np.load('tail_p_0.0625.npz')
b=np.load('loaded_p_0.0625.npz')
for key in a.files:
 print(key,'max difference',abs(a[key]-b[key]).max())
PY
