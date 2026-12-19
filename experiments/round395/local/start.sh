set -eu
cd "$(dirname "$0")"
r=$1;gpu=$((r+3))
src=$(cat ../../round392/core/host)/s$r
d=$(ssh cloudml2 'mktemp -d /tmp/local395.XXXXXXXX');echo "$d">host$r
COPYFILE_DISABLE=1 tar cf - protocol.md launch.py |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && cp $src/core $src/core.cu $src/profile$r.bin . && test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 60000 && export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+43200)) && { nohup python3 launch.py $r $src >log 2>&1 </dev/null & }"
