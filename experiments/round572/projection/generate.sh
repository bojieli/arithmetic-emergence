set -eu
py=../../round408/clocks/.venv/bin/python
for f in wide wideemit mirror2 core; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
"$py" -u mirror2.py >neutral.txt &
p0=$!
for a in 0 1 -1 1j -1j .6+.8j; do
 ( "$py" emit.py "$a" && "$py" project.py "$a" ) &
done
wait
