set -eu
cd "$(dirname "$0")"
r=$1;gpu=$((2*(r-1)))
src=$(cat ../../round392/core/host)/s$r
d=$(ssh cloudml2 'mktemp -d /tmp/refine393.XXXXXXXX')
echo "$d">host$r
COPYFILE_DISABLE=1 tar cf - build.py run.py protocol.md |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && cp $src/sym$r.cu $src/profile$r.bin $src/n540*.dat $src/n540*.json . && python3 build.py $r && test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 70000 && export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 && { nohup bash -ec '/usr/local/cuda/bin/nvcc -arch=native -O3 refine.cu -o refine;python3 run.py $r' >log 2>&1 </dev/null & }"
