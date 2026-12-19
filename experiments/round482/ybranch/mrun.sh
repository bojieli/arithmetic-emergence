set -eu
tar -cf - mixedcheck.py hill.py weak.py -C ../../round486/* mixed.py | ssh cloudml3 'cd /public-tools/r482; tar -xf -; nohup env OPENBLAS_NUM_THREADS=1 python3 mixedcheck.py "../r486/rawm*_1.0_400.0_3_0.npz" >mixed.txt 2>&1 </dev/null & echo $!'
