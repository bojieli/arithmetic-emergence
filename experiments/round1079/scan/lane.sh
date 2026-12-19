set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 g=$1
 if [ "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50 ];then
 nohup sh worker.sh "$1" "$2" "$3" "$4" </dev/null >gpu$g.log 2>&1 &
 echo "$1 $2 $3 $4 $!" >>pids
 fi
 shift 4
done
cat pids
