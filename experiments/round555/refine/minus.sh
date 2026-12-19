set -eu
cd /public-tools/r555
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 PYTHONPATH=/public-tools/r488/py CUDA_VISIBLE_DEVICES=0
while [ "$(readlink /proc/32507/cwd)" = "$PWD" ];do sleep 5;done
test -s mixed_rest_0.005_2100_1.25_0.05_70.npz
test "$(nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
python3 -u long.py mixed rest -.005 1.25 .05
