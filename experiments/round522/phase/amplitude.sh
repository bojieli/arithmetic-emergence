set -eu
cd /public-tools/r522
export CUDA_VISIBLE_DEVICES=2 OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 2 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
nohup python3 -u amplitude.py 2 >amplitude.log 2>&1 </dev/null & echo $!
