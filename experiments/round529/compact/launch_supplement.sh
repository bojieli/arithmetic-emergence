set -eu
export CUDA_VISIBLE_DEVICES=1 OPENBLAS_NUM_THREADS=1
used=$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)
[ "$used" -lt 20 ] || exit 3
nohup python3 supplement.py >supplement.log 2>&1 </dev/null & echo $!
