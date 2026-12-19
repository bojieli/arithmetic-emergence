set -eu
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=6 OPENBLAS_NUM_THREADS=1
sha256sum -c alt.sha256
ln -s alt.npz media.npz
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 xor.cu -o xor
nohup sh -ec 'for i in 0 1 2 3; do python3 -u altworker.py "$i" > "$i.log";done;echo DONE' </dev/null >all.log 2>&1 &
echo "$!"
