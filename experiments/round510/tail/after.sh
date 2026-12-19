set -eu
cd /public-tools/r510
export CUDA_VISIBLE_DEVICES=2 OPENBLAS_NUM_THREADS=1
while [ -d /proc/846483 ] && [ "$(readlink /proc/846483/cwd)" = "$PWD" ]; do sleep 5;done
test "$(nvidia-smi -i 2 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
python3 -u sep.py 2
