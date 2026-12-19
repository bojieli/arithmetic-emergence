set -eu
cd /public-tools/r564
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
ln -s ../r518/mixed.npz .
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
for i in 0 5;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$i
 if [ "$i" = 0 ];then
 nohup bash -c 'set -e;for eps in .005 -.005;do python3 -u long.py mixed medium $eps 1.5 .05;done' >gpu0.log 2>&1 </dev/null &
 else
 nohup python3 -u long.py mixed rest -.005 1.0 .05 >gpu5.log 2>&1 </dev/null &
 fi
 echo $i $! >>pids
done
