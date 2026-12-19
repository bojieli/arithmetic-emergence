set -eu
cd "$(dirname "$0")"
r=$1;gpu=$((r+1));src=$(cat ../../round389/clocks/host$r)
d=$(ssh cloudml 'mktemp -d /tmp/matched391.XXXXXXXX')
echo "$d">host$r
sed -e 's/+([[]1,1[]] if restored else \[\])/+[1]/' -e 's/\[1.2,1.,.9,1.1\]/[1.2,1.]/' ../../round386/box/launch.py >launch$r.py
grep -F '+[1]' launch$r.py
COPYFILE_DISABLE=1 tar cf - launch$r.py protocol.md|ssh cloudml "cd $d && tar xf - 2>/dev/null && cp $src/profile$r.bin $src/power.cu . && cp $src/power sym$r && test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 55000 && export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+43200)) && { nohup python3 launch$r.py $r >log 2>&1 </dev/null & }"
