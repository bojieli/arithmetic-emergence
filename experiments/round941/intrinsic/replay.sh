#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c future.sha256
for file in intrinsic train masks integrate memory;do
    if [ "$file" = train ];then out=training;else out=$file;fi
    "$P" -B "$file.py" > "$out.txt"
done
"$P" -B -c 'from controls import pooled; pooled()' > controls.txt
