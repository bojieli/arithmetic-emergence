set -eu
cd /public-tools/r567/$1
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
if [ -d /public-tools/r528 ];then export PYTHONPATH=/public-tools/r488/py;prev=r528;else prev=r518;fi
ln -s /public-tools/$prev/mixed.npz .
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
shift
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 nohup bash -c 'set -e; for mode in $1;do python3 -u long.py mixed "$mode" 0 1.5 .05;done' _ "$(echo $2|tr , ' ')" >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>pids
 shift 2
done
