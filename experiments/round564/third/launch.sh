set -eu
cd /public-tools/r564
mkdir started
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
if [ -d ../r528 ];then export PYTHONPATH=/public-tools/r488/py;prev=r528;else prev=r526;fi
if [ "$prev" = r526 ];then /usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve;else ln -s ../$prev/evolve .;fi
ln -s ../$prev/$1.npz .
family=$1;shift
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 nohup bash -c 'set -e; for mode in $3;do python3 -u long.py "$1" "$mode" "$2" 1.0 .05;done' _ "$family" "$2" "$(echo "$3"|tr , ' ')" >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>started/pids
 shift 3
done
