set -eu
cd /public-tools/r545
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=0
ln -s ../r526/pure.npz .
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
test "$(nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
nohup bash -c 'set -e; for mode in rest kick; do python3 -u long.py pure "$mode" 0 1.5 .05; done' >gpu0.log 2>&1 </dev/null &
echo $! >pid
