set -eu
cd /public-tools/r518
export CUDA_VISIBLE_DEVICES=6 PYTHONPATH=/public-tools/r410/py OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
ln -sf ../r503/profiles/mixed.npz .
ln -sf ../r503/evolve .
for mode in rest boost;do for eps in .005 -.005;do python3 -u breath.py mixed $mode $eps 2 .1;done;done
