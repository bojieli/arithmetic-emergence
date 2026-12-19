set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
shasum -a 256 -c boost.sha256
for f in modes boost forecast sensitivity controls notch harmonic; do "$py" "$f.py" >"$f.txt"; done
"$py" score.py > scores.txt
