set -eu
cd /public-tools/r569
mkdir started
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
if test -d ../r528;then export PYTHONPATH=/public-tools/r488/py;ln -s ../r528/mixed.npz .;elif test -s ../r518/mixed.npz;then ln -s ../r518/mixed.npz .;else ln -s ../r565/mixed.npz .;fi;test -s mixed.npz
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 nohup python3 -u long.py mixed "$2" "$3" 1.5 .05 >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>started/pids
 shift 3
done
