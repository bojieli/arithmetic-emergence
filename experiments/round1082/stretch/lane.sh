set -eu
export TMPDIR=$PWD
for f in weak.npz mixed.npz pure.npz 2_2.bin;do ln -s /public-tools/$1/$f .; test -s $f;done
shift
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
while [ $# -gt 0 ];do
 nohup sh worker.sh "$1" "$2" "$3" "$4" </dev/null >gpu$1.log 2>&1 &
 echo "$1 $! $2 $3 $4" >>pids
 shift 4
done
cat pids
