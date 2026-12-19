set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 g=$1;law=$2;h=$3;dr=$4;shift 4
 nohup sh worker.sh "$g" "$law" "$h" "$dr" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $law $h $dr" >>pids
done
cat pids
