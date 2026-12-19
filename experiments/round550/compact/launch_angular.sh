set -eu
export CUDA_VISIBLE_DEVICES=1 OPENBLAS_NUM_THREADS=1
while [ "$(wc -l <log)" -lt 11 ];do sleep 1;done
while [ "$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 20 ];do sleep 1;done
python3 angular.py
