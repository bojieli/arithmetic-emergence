set -eu
r=$1
d=$(cat ../../round379/relax/host$r)
g=$((r+1))
j=$(ssh cloudml 'mktemp -d /public-tools/curve380.XXXXXXXX')
echo "$j" >host$r
COPYFILE_DISABLE=1 tar cf - sample.cu launch.py protocol.md |ssh cloudml "cd $j && tar xf - 2>/dev/null && cp $d/vary.cu $d/profile20.bin $d/t${r}_1?_250_31_3.* $d/t${r}_1?_250_0_0.* . && test \$(nvidia-smi -i $g --query-gpu=memory.free --format=csv,noheader,nounits) -gt 60000 && export CUDA_VISIBLE_DEVICES=$g && { nohup python3 launch.py $r >log 2>&1 </dev/null & }"
