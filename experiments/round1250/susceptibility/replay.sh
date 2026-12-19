set -eu
PY=${PY:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
if [ "${1:-}" = full ]; then
 "$PY" correct.py
 "$PY" gyro.py
 for k in tangent stable gyro; do clang++ -std=c++17 -O3 -mcpu=native "$k.cpp" -o "$k"; done
 "$PY" run.py
 "$PY" stable.py
 "$PY" gyrojobs.py
 "$PY" extended.py
 "$PY" cutoff.py
fi
"$PY" -c 'from score import score;[score(k) for k in "tsg"]'
"$PY" analyze.py
"$PY" peaks.py
"$PY" cancellation.py
"$PY" validate_late.py
"$PY" check_cut.py
