set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then "$py" generate.py; fi
"$py" score.py | diff -u replicate.txt -
"$py" summary.py | diff -u summary.txt -
"$py" compare.py | diff -u compare.txt -
