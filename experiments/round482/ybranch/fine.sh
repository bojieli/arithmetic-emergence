set -eu
ssh cloudml3 'cat >/public-tools/r482/finish.py' <finish.py
ssh cloudml3 'cd /public-tools/r482; for w in 0.394591845 0.407 0.412 0.414;do nohup env OPENBLAS_NUM_THREADS=1 python3 finish.py "../r486/rawm${w}_0.5_500.0_4_0.npz" >f$w.txt 2>&1 </dev/null & echo $!; done'
