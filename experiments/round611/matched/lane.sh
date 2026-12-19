set -eu
cd /public-tools/r611
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
if test -d /public-tools/r488/py;then export PYTHONPATH=/public-tools/r488/py;fi
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
while [ $# -gt 0 ];do
 test -s "$2.npz"
 export CUDA_VISIBLE_DEVICES=$1
 nohup bash -c 'set -e
 while [ "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 10;done
 python3 -u long.py "$2" rest 0 1.5 .05
 exec python3 -u long.py "$2" kick 0 1.5 .05' _ "$1" "$2" >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>pids
 shift 2
done
cat pids
