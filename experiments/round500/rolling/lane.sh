set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py
if [ "$2" = 4 ];then family=weak;elif [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
idx=$(($1%4))
old=(rest boost kick slow)
while ! test -s long/${family}_${old[$idx]}_352_1_.05.npy;do sleep 5;done
sleep 5
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
run() {
 out=rolling/${family}_${1/:/_}_${2}_${3}
 test ! -f "$out.npy"
 python3 -u roll.py "$family" "$1" 256 "$2" "$3" "$out"
}
modes=(tan:.001 tan:-.001 bare:.001 bare:-.001)
small=(tan:.0005 tan:-.0005 bare:.0005 bare:-.0005)
if [ "$idx" = 3 ];then run tan:0 1 .05;fi
run "${modes[$idx]}" 1 .05
if [ "$idx" = 2 ];then run tan:0 .75 .05;fi
run "${modes[$idx]}" .75 .05
if [ "$idx" = 1 ];then run tan:0 .75 .025;fi
run "${modes[$idx]}" .75 .025
run "${small[$idx]}" 1 .05
