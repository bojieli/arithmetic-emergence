set -eu
tar -cf - third_cpu.py native_0.38798_4.npz |mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; cp third_cpu.py native_0.38798_4.npz fine/; cd fine; nohup env OPENBLAS_NUM_THREADS=1 python3 third_cpu.py >third.log 2>&1 </dev/null & echo $!'
