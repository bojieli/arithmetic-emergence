set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -std=c++17 -O3 -fblocks -ffast-math solve.cpp -o solve
for run in "$@";do
    r=${run:0:3}
    d=25
    [ "$r" = 985 ] && d=50
    s=1
    [[ "$run" = *minus ]] && s=-1
    l=0
    [[ "$run" = *lin ]] && l=1
    T=720;rad=1080
    if [ "$r" = 998 ];then T=960;rad=1430;fi
    "$py" setup.py "$r" "$T" "$s" "$rad" | ./solve "$d" "$T" "$l" 4 >"$run.dat" 2>"$run.log"
done
