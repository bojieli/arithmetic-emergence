set -eu
tar cf - *.bin lane.sh move.cu energy.cuh init.py worker.sh reduce.py run.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r868 && cd /public-tools/r868 && tar xkf - && ln -s ../r840/weak.npz profile.npz && sh lane.sh 0 balanced .40 0 2 balanced .40 .0003 3 balanced .40 -.0003 1 balanced .48 0 6 balanced .48 .0003 7 balanced .48 -.0003'
