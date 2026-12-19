set -eu
tar -cf - fourth_cpu.py native_0.3894_4.npz |mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; cp fourth_cpu.py native_0.3894_4.npz fine/; cd fine; nohup env OPENBLAS_NUM_THREADS=1 python3 fourth_cpu.py >fourth.log 2>&1 </dev/null & echo $!'
