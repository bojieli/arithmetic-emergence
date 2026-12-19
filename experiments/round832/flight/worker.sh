set -eu
export CUDA_VISIBLE_DEVICES=$1
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
for mode in .32 0;do
 bash run.sh balanced "$mode" .5 .125 0 4
 bash run.sh balanced "$mode" .02 .01 0 480
done
echo DONE
