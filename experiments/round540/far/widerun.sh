set -eu
py=../../round408/clocks/.venv/bin/python
for f in wide wideemit; do clang++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
"$py" widebm.py
"$py" wideproject.py
"$py" -u wide.py 140 >wide140.txt &
p=$!
"$py" -u wide.py 180 >wide180.txt
wait "$p"
