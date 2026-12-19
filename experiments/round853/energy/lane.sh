set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 g=$1;law=$2;mode=$3;fixed=$4;tag=$5;shift 5
 (cd "$tag"; nohup sh ../worker.sh "$g" "$law" "$mode" "$fixed" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $law $mode $fixed" >>../pids)
done
cat pids
