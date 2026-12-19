set -eu
export CUDA_VISIBLE_DEVICES=$1
while ! grep -q DONE /public-tools/r1048/gpu$1.log;do sleep 10;done
while [ "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 10;done
bash run.sh high m200 .04 .01 2 2
bash run.sh rest m200 .04 .01 980 2
bash run.sh high m200 .04 .01 960 2
echo DONE
