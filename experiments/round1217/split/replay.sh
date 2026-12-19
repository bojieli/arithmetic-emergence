set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
if test "$#" -gt 0; then "$py" build.py > trials.repeat; fi
"$py" score.py > score.repeat
"$py" lag.py > lag.repeat
diff -u score.log score.repeat
diff -u lag.log lag.repeat
"$py" decompose.py > decomposition.repeat
diff -u decomposition.log decomposition.repeat
