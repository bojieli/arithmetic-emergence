set -eu
export CUDA_VISIBLE_DEVICES=$1
if [ "$1" = 4 ];then while ! grep -q DONE ../r846/gpu4.log;do sleep 10;done;fi
law=$2; mode=$3
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$4" 4
bash run.sh "$law" "$mode" .02 .01 "$4" 240
echo DONE
