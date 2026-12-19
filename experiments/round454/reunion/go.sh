set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
g++ -std=c++17 -O3 wave.cpp -o wave
"$py" run.py
"$py" score.py
g++ -std=c++17 -O3 -ffast-math force.cpp -o force
"$py" force_run.py
