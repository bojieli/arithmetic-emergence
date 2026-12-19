set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1
if [ "$2" = 4 ];then family=weak;elif [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
prev=$(awk -v i=$1 '$1==i {print $2}' ../r494/shifted/pids)
while [ -e /proc/$prev ] && [ "$(readlink /proc/$prev/cwd)" = /public-tools/r494 ]; do sleep 10;done
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
modes=(rest boost kick slow)
python3 -u run.py "$family" "${modes[$(($1%4))]}"
