set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for p in frozen prediction data;do shasum -a 256 -c "$p.sha256";done
"$py" score.py >results.log
"$py" free_score.py >free_replayed.log
"$py" radialcheck.py >radial_replayed.log
"$py" validate.py >validation.log
