set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then
    "$py" shell.py
    "$py" refine.py
    "$py" branch.py | diff -u branch.txt -
fi
"$py" score.py | diff -u scores.txt -
"$py" cadence.py | diff -u fine.txt -
