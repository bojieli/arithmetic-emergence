#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c enclosure.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -std=c++17 -O3 enclose.cpp -o "$dir/enclose"
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 nodes.py --rings > "$dir/nodes"
"$dir/enclose" < "$dir/nodes" > enclosure.txt
python3 - <<'PYTHON'
rows={}
for line in open("enclosure.txt"):
 n,s,m,x,y,z=map(float,line.split())
 rows[n,s,m]=z
 assert abs(x/(x+y)-z)<1e-13 and 0<z<.49
for s in (6,12,24,48,96):
 for m in range(2):
  assert abs(rows[96,s,m]-rows[64,s,m])<.001
PYTHON
