set -eu
cd /public-tools/r608/"$1";shift
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
if test -d /public-tools/r488/py;then export PYTHONPATH=/public-tools/r488/py;fi
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
while [ $# -gt 0 ];do
 test -s "$2.npz"
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 nohup python3 -u long.py "$2" "$3" "$4" 1.5 .05 >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>pids
 shift 4
done
cat pids
