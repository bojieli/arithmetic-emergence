set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -std=c++17 -arch=native -O3 move.cu -o move
for g in 1 6 7;do
 case $g in 1) a=3;b=6;;6) a=4;b=7;;7) a=5;b=8;;esac
 used=$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)
 test "$used" -lt 50
 nohup sh worker.sh "$g" "$a" "$b" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $a $b" >>pids
done
cat pids
