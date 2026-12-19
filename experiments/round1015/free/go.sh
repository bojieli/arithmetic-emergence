set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for tag in plus minus;do
  s=1
  [ "$tag" = minus ] && s=-1
  "$py" setup.py 1014 720 "$s" 1080 | ../../round996/neutral/solve 50 720 0 4 >"1014$tag.dat" 2>"1014$tag.log"
done
