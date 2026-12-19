set -eu
cd /public-tools/r549
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=5
ln -s ../r526/evolve .
ln -s ../r526/pure.npz .
test "$(nvidia-smi -i 5 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
nohup bash -c 'set -e; for eps in .005 -.005;do python3 -u long.py pure rest "$eps" 1.25 .05;done' >gpu5.log 2>&1 </dev/null &
echo $! >pid
