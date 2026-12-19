set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; job=$3; h=$4
while :;do
 used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
case "$h" in
 .08) dt=.04;;
 .04) dt=.02;;
 .02) dt=.01;;
 *) exit 12;;
esac
# h=.08 cannot resolve the 125-site tour periods at ±100? 100/.08/125=10 exactly.
bash run.sh "$law" "$job" "$h" "$dt" 2 2
echo pilot
bash run.sh "$law" "$job" "$h" "$dt" 720 2
case "$job" in mw240) next=m240;; ww240) next=l240;; esac
bash run.sh "$law" "$next" "$h" "$dt" 720 2
echo DONE
