set -eu
tar -cf - continue.py seed.py |ssh cloudml3 'cd /public-tools/r482; tar -xf -; nohup env OPENBLAS_NUM_THREADS=1 python3 seed.py cross0.396_0.5.npz >seeding.txt 2>&1 </dev/null & echo $!'
