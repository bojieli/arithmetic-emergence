set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; mode=$3
if [ "$1" = 7 ];then while ! grep -q "^DONE" ../r846/gpu$1.log;do sleep 10;done;fi
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$4" 4
bash run.sh "$law" "$mode" .02 .005 "$4" 240
echo DONE
