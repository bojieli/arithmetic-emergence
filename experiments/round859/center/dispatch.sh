set -eu
tar cf - *.bin lane.sh move.cu energy.cuh init.py worker.sh reduce.py run.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r859b && cd /public-tools/r859b && tar xkf - && ln -s ../r840/weak.npz profile.npz && sh lane.sh 1 balanced .48 0 6 balanced .48 .0003 7 balanced .48 -.0003'
