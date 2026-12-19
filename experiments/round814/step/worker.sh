set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; mode=$3
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$4" 4
bash run.sh "$law" "$mode" .02 .005 "$4" 240
if test "$2" = balanced && test "$3" = .50;then bash run.sh balanced .30 .02 .005 "$4" 240;fi
if test "$4" = 0;then bash run.sh balanced 0 .02 .005 0 240;fi
echo DONE
