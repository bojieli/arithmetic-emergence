set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2; mode=$3
case "$1" in 4|6) if [ -d ../r814 ]; then while ! grep -q "^DONE" ../r814/gpu$1.log;do sleep 10;done;fi;; esac
if test -f ../r823/gpu$1.log;then while ! grep -q "^DONE" ../r823/gpu$1.log;do sleep 10;done;fi
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
bash run.sh "$law" "$mode" .5 .125 "$4" 4
bash run.sh "$law" "$mode" .02 .01 "$4" 240
if test "$4" = 0;then bash run.sh "$law" 0 .02 .01 0 240;fi
bash run.sh "$law" .50 .02 .01 "$4" 240
echo DONE
