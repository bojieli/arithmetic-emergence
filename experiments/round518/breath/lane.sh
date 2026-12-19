set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1
h=1.5
if [ "$2" = 4 ];then family=mixed; h=1.25;elif [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
prev=$(awk -v i=$1 '$1==i {print $2}' ../r503/period/pids)
while [ -e /proc/$prev ] && [ "$(readlink /proc/$prev/cwd)" = /public-tools/r503 ]; do sleep 10;done
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
mode=rest;eps=.005
if [ $(($1%4)) -gt 1 ];then mode=boost;fi
if [ $(($1%2)) = 1 ];then eps=-.005;fi
python3 -u breath.py "$family" "$mode" "$eps" "$h" .05
