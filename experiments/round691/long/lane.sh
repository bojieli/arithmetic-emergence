set -eu
cd /public-tools/r691
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native cube.cu -o cube
while [ $# -gt 0 ];do
 g=$1;name=$2;src=$3;shift 3
 mkdir "$name"
 cp "$src.bin" "$name/init.bin"
 export CUDA_VISIBLE_DEVICES=$g
 (cd "$name";export prev=$(awk -v g="$g" '$1==g{print $2}' ../../r681/pids)
 test -n "$prev"
 nohup sh -c 'while kill -0 "$prev" 2>/dev/null;do sleep 8;done;while :;do u=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$u" -lt 50 ] && break;sleep 6;done;exec ../cube 80 4 .25 1000000 1.15 220 .06 1' </dev/null >"$name.txt" 2>gpu.log &
 echo "$g $! $name" >>../pids)
done
cat pids
