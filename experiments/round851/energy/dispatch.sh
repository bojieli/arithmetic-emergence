set -eu
tar cf - *.bin lane.sh move.cu energy.cuh init.py worker.sh reduce.py run.sh |mier-connect ssh cloudml5 -- 'mkdir /public-tools/r851 && cd /public-tools/r851 && tar xkf - && ln -s ../r764/weak.npz profile.npz && sh lane.sh 0 balanced .48 0 1 balanced .40 0 2 balanced .25 0 3 balanced 0 0'
