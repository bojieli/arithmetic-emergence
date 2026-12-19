set -eu
tar -cf - odd.py -C ../../round444/radiation radial.cpp init.py | ssh cloudml3 'cd /public-tools/r451; tar -xf -; nohup env OPENBLAS_NUM_THREADS=1 python3 odd.py >odd.log 2>&1 </dev/null & echo $!'
