set -eu
export CUDA_VISIBLE_DEVICES=$1 EDGE=$2
mkdir "$1"
cd "$1"
ln -s ../init.py ../run.sh ../move ../reduce.py ../2_2.bin ../pure.npz ../weak.npz ../mixed.npz .
bash run.sh high "$3" .04 "$4" 2 2
bash run.sh high "$3" .04 "$4" 960 2
echo DONE
