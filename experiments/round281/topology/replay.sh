#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B - <<'PY'
import hashlib
for line in open('protocol.sha256'):
    h,p=line.split()
    assert hashlib.sha256(open(p,'rb').read()).hexdigest()==h
PY
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
${CXX:-c++} -std=c++17 -O3 scan.cpp -o "$tmp/scan"
${CXX:-c++} -std=c++17 -O3 folded.cpp -o "$tmp/folded"
"$tmp/scan" > diagnostics.txt
"$tmp/folded" > folded.txt
python3 -B certify.py > summary.txt
cat diagnostics.txt summary.txt
