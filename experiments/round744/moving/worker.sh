set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; mode=$3; fixed=$4
while :;do
 used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$fixed" 4
for pair in .08:.04 .04:.02 .02:.01;do
 bash run.sh "$law" "$mode" "${pair%:*}" "${pair#*:}" "$fixed" 240
done
echo DONE
