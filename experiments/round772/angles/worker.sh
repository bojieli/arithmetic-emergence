set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; h=$3; dr=$4
case "$h" in
 .08) dt=.04;;
 .04) dt=.02;;
 .02) dt=.01;;
 *) exit 12;;
esac
while :; do
 used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$h" "$dt" "$dr" 2
echo pilot
bash run.sh "$law" "$h" "$dt" "$dr" 440
echo DONE
