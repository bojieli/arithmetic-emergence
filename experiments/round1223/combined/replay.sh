set -eu
PY=${PY:-../../round408/clocks/.venv/bin/python}
"$PY" generate.py
"$PY" adapt.py
shasum -a 256 -c freeze.sha256
clang++ -std=c++17 -O3 -mcpu=native combined.cpp -o combined
"$PY" run.py
"$PY" score.py
"$PY" verify.py
"$PY" dispersion.py
"$PY" transfer.py
"$PY" measured.py
