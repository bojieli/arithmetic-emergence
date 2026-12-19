set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -std=c++17 translation.cu -o translation
for i in $(seq 0 $(($2-1))); do
 if test -f gpu$i.pid && kill -0 $(cat gpu$i.pid) 2>/dev/null; then continue; fi
 CUDA_CACHE_DISABLE=1 nohup python3 jobs.py "$i" $(($1+i)) </dev/null >gpu$i.log 2>&1 &
 echo $! >gpu$i.pid
done
