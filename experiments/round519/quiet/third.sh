set -eu
tar -cf - third.py|mier-connect ssh cloudml 'cd /public-tools/r519; tar -xf -'
mier-connect ssh cloudml 'set -e; cd /public-tools/r519; test "$(wc -l <fine/third.log)" -eq 3; for gpu in 2 3; do v=0.024; if [ "$gpu" = 2 ];then v=0.016;fi; nohup env TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 third.py $v >third$gpu.log 2>&1 </dev/null & echo $!;done'
