set -eu
cd "$(dirname "$0")"
r=$1;gpu=$((r*4-1))
src=$(cat ../../round392/core/host)/s$r
ref=$(cat ../../round393/refine/host$r)
d=$(ssh cloudml2 'mktemp -d /tmp/matched397.XXXXXXXX')
echo "$d">host$r
sed 's/^s=Path.*/s=Path("core.cu").read_text()/' ../../round393/refine/build.py >build$r.py
sed 's/\[540,700\]/[700,600]/;s/if ref.exists() and v==0:/if False:/;s/\.49)/.46)/' ../../round395/local/launch.py >launch$r.py
COPYFILE_DISABLE=1 tar cf - protocol.md verify.py build$r.py launch$r.py|ssh cloudml2 "cd $d && tar xf - 2>/dev/null && cp $src/core.cu $src/profile$r.bin . && python3 build$r.py $r && test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 70000 && export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+43200)) && { nohup bash -ec '/usr/local/cuda/bin/nvcc -arch=native -O3 refine.cu -o core;python3 verify.py $r $src $ref; python3 launch$r.py $r $src' >log 2>&1 </dev/null & }"
