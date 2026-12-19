set -eu
PY=${PY:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$PY" graph.py
clang++ -std=c++17 -O3 -mcpu=native central.cpp -o central
"$PY" jobs.py
"$PY" score.py
"$PY" verify.py
"$PY" retention.py
