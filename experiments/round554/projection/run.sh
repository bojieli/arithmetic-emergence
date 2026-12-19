set -eu
py=../../round408/clocks/.venv/bin/python
for f in wide wideemit; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
trial(){
  "$py" emit.py "$1"
  "$py" project.py "$1"
  "$py" -u solve.py "$1" >"amp_$1.txt"
}
trial .36+.48j & p=$!
trial .6-.8j
wait "$p"
