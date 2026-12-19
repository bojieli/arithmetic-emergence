set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py
if [ "$2" = 4 ];then family=weak;elif [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
modes=(rest boost kick slow)
mode=${modes[$(($1%4))]}
while ! test -s runs/${family}_${mode}_256_.75_.05.npy;do sleep 5;done
sleep 5
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
python3 -u long.py $family $mode 352 1 .05 long/${family}_${mode}_352_1_.05
