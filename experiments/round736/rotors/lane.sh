set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 fly.cu -o fly
while [ "$#" -gt 0 ];do
 gpu=$1; lane=$2
 nohup sh worker.sh "$gpu" "$lane" >"lane$lane.log" 2>&1 </dev/null &
 echo "$! $gpu $lane" >> pids
 shift 2
done
cat pids
