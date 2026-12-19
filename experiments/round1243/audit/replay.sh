set -eu
PY=${PY:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
clang++ -std=c++17 -O3 -mcpu=native -I../../round1242/binding audit.cpp -o audit
"$PY" run.py > run.log
"$PY" checks.py > checks.log
"$PY" long.py > long.log
