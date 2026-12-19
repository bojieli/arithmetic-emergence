set -eu
for f in emit full mirror2 core; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
py=../../round408/clocks/.venv/bin/python
"$py" -u mirror2.py >neutral.txt &
a=$!
"$py" bm.py && "$py" cubic.py &
b=$!
"$py" bmcut.py && "$py" cut.py &
c=$!
wait "$a"
wait "$b"
"$py" -u cubic_full.py >full.txt &
d=$!
wait "$c"
"$py" -u cutfull.py >cutfull.txt
wait "$d"
