set -eu
export CUDA_VISIBLE_DEVICES=$1 EDGE=$2
while [ "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 10;done
bash run.sh high l200 .04 .01 2 2
if [ "$EDGE" = 60 ];then bash run.sh rest l200 .04 .01 980 2;fi
bash run.sh high l200 .04 .01 960 2
echo DONE
