set -eu
cd /public-tools/r542
ln -s ../r526/evolve .
ln -s ../r526/pure.npz .
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=5 OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 5 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
nohup python3 -u long.py pure strong 0 1.5 .05 >run.log 2>&1 </dev/null &
echo $! >pid
