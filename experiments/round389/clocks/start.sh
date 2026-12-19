set -eu
cd "$(dirname "$0")"
r=$1
src=$(cat ../../round386/box/host$r)
gpu=$((r-1))
d=$(ssh cloudml 'mktemp -d /tmp/clock389.XXXXXXXX')
echo "$d">host$r
COPYFILE_DISABLE=1 tar cf - launch.py build.py protocol.md |ssh cloudml "cd $d && tar xf - 2>/dev/null && cp $src/sym$r.cu $src/profile$r.bin . && python3 build.py $r && test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 60000 && export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+43200)) && { nohup bash -ec '/usr/local/cuda/bin/nvcc -arch=native -O3 power.cu -o power;python3 launch.py $r $src' >log 2>&1 </dev/null & }"
