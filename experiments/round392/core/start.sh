set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml2 'mktemp -d /tmp/core392.XXXXXXXX');echo "$d">host
COPYFILE_DISABLE=1 tar cf - protocol.md build.py run.py|ssh cloudml2 "cd $d && tar xf - 2>/dev/null && mkdir s1 s2"
for r in 1 2;do
 j=$((r+2))
 ssh cloudml "cd $(cat ../../round386/box/host$r);tar cf - sym$r.cu profile$r.bin n???_s${r}_a12_dt250_v0_0.* n???_s${r}_a12_dt250_v31_${j}.*" |ssh cloudml2 "cd $d/s$r && tar xf -"
done
ssh cloudml2 "cd $d && python3 build.py && test \$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits) -lt 55000 && export CUDA_VISIBLE_DEVICES=6 OPENBLAS_NUM_THREADS=1 && { nohup bash -ec 'for r in 1 2;do (cd s\$r; /usr/local/cuda/bin/nvcc -arch=native -O3 core.cu -o core);done; python3 run.py' >log 2>&1 </dev/null & }"
