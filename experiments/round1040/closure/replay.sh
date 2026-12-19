set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
shasum -c forecast.sha256
if [ "${1:-}" = full ];then sh free.sh;fi
for tag in scalar motion checks cross along;do "$py" "$tag.py" > "$tag.replay";done
"$py" verify.py > verified.txt
for tag in local curvature;do "$py" "$tag.py" > "$tag.replay";done
