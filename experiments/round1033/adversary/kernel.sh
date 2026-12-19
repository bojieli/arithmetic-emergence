set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
"$py" build.py
clang++ -O3 -std=c++17 -Wno-return-type adj.cpp -o adj
for q in l p;do "$py" -u detector.py "$q" > "$q.log" & done
wait
