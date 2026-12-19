set -eu
cd /public-tools/r560
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$1
ln -s ../r526/pure.npz .
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
nohup python3 -u long.py pure "$2" 0 1.5 .05 >gpu$1.log 2>&1 </dev/null &
echo $! >pid
