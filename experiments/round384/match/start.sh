set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml2 'mktemp -d /public-tools/match384.XXXXXXXX')
echo "$d" >host
COPYFILE_DISABLE=1 tar cf - protocol.md launch.py |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && mkdir s1 s2 && cp $(cat ../../round383/restore/host1)/*[0e].[bc][iu]* s1 && cp $(cat ../../round383/restore/host2)/*[0e].[bc][iu]* s2"
ssh cloudml2 "cd $d && test \$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits) -lt 10 && export CUDA_VISIBLE_DEVICES=6 OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+40000)) && { nohup bash -ec 'for s in s1 s2; do (cd \$s; sed -i \"s@double center=h.u\\[59\\]/h.u\\[30\\]@double center=h.u[62]/h.u[10]@\" restore.cu; grep -F \"double center=h.u[62]/h.u[10]\" restore.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 restore.cu -o vary);done;for r in 1 2; do (cd s\$r; python3 ../launch.py \$r);done' >log 2>&1 </dev/null & }"
