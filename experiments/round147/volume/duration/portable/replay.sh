#!/bin/sh
set -eu
python3 - <<'PY'
import hashlib,pathlib
for line in pathlib.Path('archive.sha256').read_text().splitlines():
    a,p=line.split()
    assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==a
PY
python3 verify.py
