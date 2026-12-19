set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
for src in make evolve;do clang++ -std=c++17 -O3 -march=native -ffast-math "$src.cpp" -o "$src";done
for k in 1 2;do
 ./make "$k" .08 .008 "$k"
 sh refine.sh "$k"
done
"$PY" check.py 1 2 > checks.txt
"$PY" score.py > score.txt
"$PY" follow.py >follow.txt
"$PY" reference.py
"$PY" inverse.py >inverse.txt
