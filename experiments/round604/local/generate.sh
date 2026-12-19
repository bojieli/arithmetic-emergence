set -eu
py=../../round408/clocks/.venv/bin/python
for f in wide wideemit mirror2 core; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
"$py" -u mirror2.py >neutral.txt &
p0=$!
trial() {
 "$py" emit.py "$1"
 "$py" project.py "$1"
 "$py" - "$1" <<'PY'
from pathlib import Path
import sys
Path(f'emit_{sys.argv[1]}.npy').unlink()
PY
}
for a in 0 1 -1; do trial "$a" & done
wait
for a in 1j -1j .6+.8j; do trial "$a" & done
wait
