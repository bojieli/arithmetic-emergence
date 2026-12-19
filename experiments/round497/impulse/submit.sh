set -eu
tar -cf - "$1.py" | mier-connect ssh cloudml "cd /public-tools/r497; tar -xf -; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv; for gpu in 2 3; do w=0.407; if [ \"\$gpu\" = 2 ];then w=0.394591845;fi; nohup env TMPDIR=\$PWD CUDA_VISIBLE_DEVICES=\$gpu OPENBLAS_NUM_THREADS=1 python3 $1.py \$w >$1\$gpu.log 2>&1 </dev/null & echo \$!;done"
