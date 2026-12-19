set -eu
export CUDA_VISIBLE_DEVICES=$1 EDGE=240
test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
T=1920
if [ "$2" = rest ];then T=1940;fi
bash run.sh "$2" "$3" .04 "$4" "$T" 2
echo DONE
