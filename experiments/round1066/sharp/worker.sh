set -eu
export CUDA_VISIBLE_DEVICES=$1
while ! grep -q DONE /public-tools/$5/gpu$1.log;do sleep 10;done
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
bash run.sh "$law" "$job" "$h" "$dt" 960 2
for next in m200 p200;do bash run.sh "$law" "$next" "$h" "$dt" 960 2;done
echo DONE
