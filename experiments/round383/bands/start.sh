set -eu
r=$1
src=$(cat ../../round379/relax/host$r)
d=$(ssh cloudml 'mktemp -d /public-tools/bands383.XXXXXXXX')
echo "$d" >host$r
g=$((r+1))
COPYFILE_DISABLE=1 tar cf - protocol.md slice.cu run.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && cp $src/vary.cu $src/profile20.bin $src/t${r}_1[02]_250_31_3.* $src/t${r}_1[02]_250_0_0.* . && test \$(nvidia-smi -i $g --query-gpu=memory.free --format=csv,noheader,nounits) -gt 60000 && export CUDA_VISIBLE_DEVICES=$g OPENBLAS_NUM_THREADS=1 && { nohup python3 run.py $r >log 2>&1 </dev/null & }"
