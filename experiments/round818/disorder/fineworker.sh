set -eu
export CUDA_VISIBLE_DEVICES=$1
law=$2;mode=$3;h=$4
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
if [ ! -f "${law}_${mode}_.5_0_4.txt" ];then bash run.sh "$law" "$mode" .5 .125 0 4;fi
case $h in .04) dt=.02;; .02) dt=.01;; esac
bash run.sh "$law" "$mode" "$h" "$dt" 0 240
echo DONE
