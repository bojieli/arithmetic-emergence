set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then
 "$py" kg.py > linear.repeat
 "$py" full.py > full.repeat
fi
"$py" score.py > score.repeat
"$py" predict.py > predict.repeat
diff -u score.log score.repeat
diff -u predict.log predict.repeat
