set -eu
export CUDA_VISIBLE_DEVICES=$1 EDGE=$2
h=$3;dr=$4;law=$5;T=$6
while [ "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 20;done
mkdir "$1"
cd "$1"
ln -s ../init.py ../run.sh ../move ../reduce.py ../2_2.bin ../mixed.npz .
bash run.sh "$law" m200 "$h" .01 2 "$dr"
bash run.sh "$law" m200 "$h" .01 "$T" "$dr"
echo DONE
