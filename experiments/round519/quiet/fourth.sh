set -eu
gpu=$1
case $gpu in 2|3) ;; *) exit 1;;esac
tar -cf - fourth.py|mier-connect ssh cloudml "set -e; cd /public-tools/r519; tar -xf -; test \"\$(wc -l <fine/fourth.log)\" -eq 8; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv; test \"\$(wc -l <t$gpu.log)\" -eq 2;test \"\$(wc -l <l$gpu.log)\" -eq 2; if [ '$gpu' = 2 ];then test \"\$(wc -l <third$gpu.log)\" -eq 2;fi; test ! -f fourth$gpu.log; nohup env TMPDIR=\$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 fourth.py $gpu >fourth$gpu.log 2>&1 </dev/null & echo \$!"
