set -eu
cd /public-tools/r526
mkdir started
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
 export CUDA_VISIBLE_DEVICES=$1
 nohup python3 -u breath.py "$2" kick "$3" 1.5 .05 >gpu$1.log 2>&1 </dev/null &
 echo $1 $! |tee -a started/pids
 shift 3
done
