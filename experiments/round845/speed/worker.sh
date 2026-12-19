set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; mode=$3
while ! grep -q "^DONE" ../$5/gpu$1.log;do sleep 10;done
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$4" 4
bash run.sh "$law" "$mode" .02 .01 "$4" 240
if [ "$3" = .48 ];then next=.10;else next=.25;fi
bash run.sh "$law" "$next" .02 .01 "$4" 240
echo DONE
 
