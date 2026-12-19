set -eu
export CUDA_VISIBLE_DEVICES=$1
while ! grep -q '^DONE' ../../r827/gpu$1.log || ! grep -q '^DONE' ../../r836/gpu$1.log;do sleep 10;done
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
for mode in .32 .18 0;do
 bash run.sh balanced "$mode" .5 .125 0 4
 bash run.sh balanced "$mode" .02 .01 0 240
done
echo DONE
