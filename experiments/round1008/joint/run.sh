set -eu
P=../../round417/relational/.venv/bin/python
clang++ -std=c++17 -mcpu=native -O3 -ffast-math long.cpp -o long
for t in "$@";do
 for hold in loaded stripped; do
   "$P" simulate.py l "$hold" "$t" &
   a=$!
   "$P" simulate.py p "$hold" "$t" &
   b=$!
   wait "$a"
   wait "$b"
 done
 "$P" test.py "$t"
done
