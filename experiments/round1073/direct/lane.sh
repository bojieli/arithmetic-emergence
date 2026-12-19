set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
launch(){
 g=$1
 test "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 nohup sh worker.sh "$@" </dev/null >gpu$g.log 2>&1 &
 echo "$g $!" >>pids
}
launch 0 l200 960 m200 720
launch 1 m200 960 p200 720
launch 2 p200 960 l200 720
launch 3 l200 1080 m200 1080 p200 1080
cat pids
