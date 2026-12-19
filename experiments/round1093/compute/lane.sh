set -eu
export TMPDIR=$PWD
sha256sum -c freeze.sha256
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 xor.cu -o xor
while [ $# -gt 0 ];do
  export CUDA_VISIBLE_DEVICES=$1 OPENBLAS_NUM_THREADS=1
  nohup python3 -u worker.py "$2" </dev/null >"$2.log" 2>&1 &
  echo "$1 $2 $!" >> pids
  shift 2
done
cat pids
