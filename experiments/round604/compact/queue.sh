set -eu
cd /public-tools/r604
export CUDA_VISIBLE_DEVICES=2 OPENBLAS_NUM_THREADS=1
while kill -0 55871 2>/dev/null;do sleep 2;done
test "$(wc -l <log)" -eq 20
test "$(nvidia-smi -i 2 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 20
python3 archive.py
