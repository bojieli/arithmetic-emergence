set -eu
cd /public-tools/r553
mkdir started
export TMPDIR=$PWD; /usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
ln -s ../r526/pure.npz .
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
for i in 2 3;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$i
 eps=.005
 if [ "$i" = 3 ];then eps=-.005;fi
 nohup bash -c 'set -e; for mode in high rest;do python3 -u long.py pure $mode "$1" 1.25 .05;done' _ "$eps" >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
