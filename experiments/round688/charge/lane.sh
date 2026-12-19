set -eu
cd /public-tools/r688
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native charge.cu -o charge
while [ $# -gt 0 ];do
 g=$1;name=$2;n=$3;h=$4;dt=$5;src=$6;shift 6
 mkdir "$name"
 cp "$src.bin" "$name/init.bin"
 export CUDA_VISIBLE_DEVICES=$g
 (cd "$name"
 export prev=$(awk -v g="$g" '$1==g{print $2}' ../../r687/pids)
 test -n "$prev"
 nohup sh -c 'while kill -0 $prev 2>/dev/null;do sleep 10;done;while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 6;done;exec ../charge "$@"' runner "$n" "$h" "$dt" 40000 1.15 220 .06 1 </dev/null >"$name.txt" 2>gpu.log &
 echo "$g $! $name" >>../pids)
done
cat pids
