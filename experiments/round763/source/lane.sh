set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 g=$1;law=$2;job=$3;h=$4;sg=$5;shift 5
 nohup sh worker.sh "$g" "$law" "$job" "$h" "$sg" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $law $job $h" >>pids
done
cat pids
