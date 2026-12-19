set -eu
py=../../round408/clocks/.venv/bin/python
"$py" prepare.py
for f in wide wideemit; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
for a in -1.0 0.5 0.0; do (
 "$py" emit.py "$a"
 "$py" project.py "$a"
 "$py" -u solve.py "$a" >"amp_$a.txt"
) & done; wait
