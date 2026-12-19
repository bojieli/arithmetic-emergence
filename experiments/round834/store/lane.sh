set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
for g in 0 1 2 3;do
 nohup sh worker.sh "$g" "$g" "$((g+4))" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $g $((g+4))" >>pids
done
cat pids
