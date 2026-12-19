set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 fly.cu -o fly
while [ $# -gt 0 ];do
 nohup sh worker.sh "$1" "$2" "$3" "$4" >gpu$1.log 2>&1 </dev/null &
 echo "$! $1 $2 $3 $4" >>pids
 shift 4
done
cat pids
