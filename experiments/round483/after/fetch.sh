set -eu
ssh cloudml3 'cd /public-tools/r483 && tar cf - base.bin half.bin dt.bin zero.bin' | tar xf -
export OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
"$py" analyze.py >results.txt
"$py" correction.py >correction.txt
cat results.txt
cat correction.txt
