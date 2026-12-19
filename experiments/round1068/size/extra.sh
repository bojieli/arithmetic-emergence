set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
"$py" extra.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type extra.cpp -o extra
for tag in weak mixed pure;do
 for w in 60 200;do "$py" check.py "$tag" 1 .0625 1000 "$w" & done
done
wait
