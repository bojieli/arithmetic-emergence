set -eu
cd /public-tools/r510
export CUDA_VISIBLE_DEVICES=2 OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 2 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
for f in ../r504/native*.npz ../r504/*_rest_*.npz ../r504/*_pair_*.npz ../r504/evolve;do ln -sf "$f" .;done
nohup python3 -u run.py 2 >log 2>&1 </dev/null & echo $!
