set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for tag in plus minus;do
    s=1
    [ "$tag" = minus ] && s=-1
    "$py" setup.py 998 960 "$s" 1430 | ../../round996/neutral/solve 25 960 0 4 >"998$tag.dat" 2>"998$tag.log"
done
