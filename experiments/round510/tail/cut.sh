set -eu
cd /public-tools/r510
export CUDA_VISIBLE_DEVICES=2 OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 2 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
python3 -u scan.py 2
