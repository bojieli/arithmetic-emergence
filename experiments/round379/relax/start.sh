set -eu
r=$1
gpu=$((1+r))
src=../../round372/canonical
if [ "$r" = 2 ];then src=../../round373/species;fi
d=$(ssh cloudml 'mktemp -d /tmp/relax379.XXXXXXXX');echo "$d" >host$r
COPYFILE_DISABLE=1 tar cf - launch.py protocol.md -C "$src" profile.py baseline.py vary.cu | ssh cloudml "cd '$d' && tar xf - 2>/dev/null && test 0 = \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) && export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu END=\$((\$(date +%s)+43200)) && { nohup bash -ec 'python3 profile.py >profiles && /usr/local/cuda/bin/nvcc -arch=native -O3 vary.cu -o vary && python3 launch.py $r && touch DONE' >log 2>&1 </dev/null & }"
