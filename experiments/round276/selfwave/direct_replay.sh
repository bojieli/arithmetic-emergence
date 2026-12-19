set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -f "$d/direct" "$d/observed"; rmdir "$d"' EXIT
c++ -O3 -std=c++17 direct.cpp -o "$d/direct"
"$d/direct" <input.txt >"$d/observed"
python3 - "$d/observed" <<'PY'
from pathlib import Path
import sys
a=[float(x) for x in Path(sys.argv[1]).read_text().split()]
b=[float(x) for x in Path('observations.txt').read_text().split()]
assert len(a)==len(b)==2052
err=max(abs(x-y)/max(1.,abs(y)) for x,y in zip(a,b))
assert err<1e-7
print("Direct solver replay maximum discrepancy",err)
PY
