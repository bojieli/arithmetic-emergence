set -eu
py=../../round408/clocks/.venv/bin/python
for f in wide wideemit; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
"$py" emit.py 1j
"$py" project.py 1j
"$py" -u mixed.py 0 >common.txt & p0=$!
"$py" -u mixed.py 1 >mixed.txt & p1=$!
wait "$p0"
wait "$p1"
shasum -a 256 common_*.npz mixed_*.npz >predictions.sha256
