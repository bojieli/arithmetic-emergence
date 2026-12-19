set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py
if [ "$2" = 4 ];then family=weak;elif [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
idx=$(($1%4))
prev=$(awk -v i=$1 '$1==i {print $2}' rolling/pids)
while [ -e /proc/$prev ] && [ "$(readlink /proc/$prev/cwd)" = "$PWD" ]; do sleep 5;done
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
Hs=(.001 -.001 .0005 -.0005)
H=${Hs[$idx]}
run(){
 out=rolling/${family}_shift_${H}_${1}_${2}
 test ! -f "$out.npy"
 python3 -u shift.py "$family" "shift:$H" 256 "$1" "$2" "$out"
}
run 1 .05
run .75 .05
run .75 .025
