set -eu
cd /public-tools/r528
mkdir started
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
ln -s ../r494/mixed.npz .
if [ "$1" = 8 ];then ln -s ../r494/pure.npz .;fi
for i in $(seq 0 $(($1-1)));do
 nohup bash lane.sh $i $1 >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
