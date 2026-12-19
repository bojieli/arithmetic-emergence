set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then "$py" launch.py > launch.repeat; fi
"$py" score.py > scores.repeat
"$py" geometry.py > geometry.repeat
diff -u scores.log scores.repeat
diff -u geometry.log geometry.repeat
