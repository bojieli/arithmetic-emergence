set -eu
r=$1
d=$(cat ../relax/host$r)
g=$((r+1))
j=$(ssh cloudml 'mktemp -d /public-tools/paths379.XXXXXXXX')
echo "$j" >path$r
COPYFILE_DISABLE=1 tar cf - replay.py protocol.md -C ../clockscore/first . | ssh cloudml "cd '$j' && tar xf - 2>/dev/null && cp '$d'/vary.cu '$d'/profile20.bin . && test \$(nvidia-smi -i $g --query-gpu=memory.free --format=csv,noheader,nounits) -gt 60000 && export CUDA_VISIBLE_DEVICES=$g && { nohup python3 replay.py $r >log 2>&1 </dev/null & }"
