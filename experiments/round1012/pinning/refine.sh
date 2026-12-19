#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" refine.py 969 base >fine969.txt & p1=$!
"$py" refine.py 990 base >fine990.txt & p2=$!
"$py" refine.py 990 restored >fine990restored.txt & p3=$!
wait "$p1"; wait "$p2"; wait "$p3"
