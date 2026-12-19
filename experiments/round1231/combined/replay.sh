set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then
 "$py" launch.py > launch.repeat
 "$py" validation.py > validation.repeat
fi
"$py" score.py > score.repeat
"$py" checks.py > checks.repeat
diff -u score.log score.repeat
diff -u checks.log checks.repeat
