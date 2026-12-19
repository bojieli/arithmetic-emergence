set -eu
export OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
"$py" refine.py >refine.log
"$py" fresh.py >fresh.log
"$py" refscore.py >refresult.txt
g++ -std=c++17 -O3 -ffast-math longax.cpp -o longax
"$py" longer.py >longer.log
"$py" longscore.py >longresults.txt
"$py" summary.py >summary.txt
