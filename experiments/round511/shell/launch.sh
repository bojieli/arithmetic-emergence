set -eu
export CUDA_VISIBLE_DEVICES=1 OPENBLAS_NUM_THREADS=1
bash build.sh
python3 -u sweep.py 1
