set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "${1:-}" = full; then
 "$py" launch.py > trials.repeat
 "$py" compact.py > compact.repeat
fi
"$py" score.py > score.repeat
"$py" check.py > check.repeat
diff -u score.log score.repeat
diff -u check.log check.repeat
