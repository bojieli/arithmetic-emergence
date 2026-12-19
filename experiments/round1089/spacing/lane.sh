set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 nohup sh worker.sh "$1" "$2" "$3" "$4" "$5" "$6" </dev/null >gpu$1.log 2>&1 &
 echo "$1 $2 $3 $4 $5 $6 $!" >>pids
 shift 6
done
cat pids
