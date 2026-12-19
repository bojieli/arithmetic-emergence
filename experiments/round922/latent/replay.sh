#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
for name in probe smooth ellipse trial validate922 winding;do
    out=$name
    if [ "$name" = validate922 ];then out=validation;fi
    "$P" -B "$name.py" > "$out.txt"
done
