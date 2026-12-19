set -eu
cd /public-tools/r595
test -s mixed.npz
test ! -f gpu1.log
while [ "$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 10;done
test -s /public-tools/r592/weak_rest_0.0_1000_1.5_0.05_70.npz
export PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=1
exec python3 -u long.py mixed rest 0 1.5 .05 >gpu1.log 2>&1
