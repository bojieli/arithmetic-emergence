set -eu
py=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
"$py" probe.py >bounds.txt
"$py" certify_rows.py >certificate.txt
"$py" nonlinear.py >nonlinear.txt
"$py" test.py >tests.txt
"$py" practical.py >practical.txt
"$py" demo.py >demo.txt
"$py" guarantee.py >guarantee.txt
"$py" finite.py >finite.txt
