set -eu
py=../../round408/clocks/.venv/bin/python
clang++ -std=c++17 -shared -fPIC -O3 ../../round537/async/extend.cpp -o extend.so
$py make.py
cat >>helpers.py <<'PY'
    R,J=ev(v,factor)
    slope=ev(np.ascontiguousarray((ticks[:,None,None]-2)*v),factor)[1]
    linear=ev(v,factor+1.)[0]-R
    return R,np.column_stack([J[:,1:],slope,linear])
h=.65
PY
OPENBLAS_NUM_THREADS=1 $py run.py
