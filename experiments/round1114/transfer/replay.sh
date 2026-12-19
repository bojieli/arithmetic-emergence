set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for p in frozen score data;do shasum -a 256 -c "$p.sha256";done
"$py" validate.py >validation.log
"$py" receiver.py >results.log
"$py" sensitivity.py >sensitivity.log
"$py" error.py >error.log
