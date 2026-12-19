set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
$py run.py > run.log
$py projection.py train 201 208 >train.log
$py projection.py test 221 232 >test.log
$py projection.py test 241 248 >>test.log
$py dt.py >half.log
sh local.sh
