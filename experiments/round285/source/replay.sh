set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 design.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/run" "$tmp/data";rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 real.cpp -o "$tmp/run"
"$tmp/run" 3 5 7 9 11 >"$tmp/data"
python3 -B score.py <"$tmp/data" >summary.txt
python3 -B - <<'PY'
import json
x=json.load(open('results.json'))
assert len(x)==11088 and min(t['amp'] for t in x)>1e-8
assert max(t['relative']for t in x)<1e-8
PY
