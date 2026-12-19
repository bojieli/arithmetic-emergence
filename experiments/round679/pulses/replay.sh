set -eu
clang++ -std=c++17 -march=native -O3 -ffast-math pulse.cpp -o pulse
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" run.py > results.txt
"$PY" local.py
"$PY" check.py > checks.txt
