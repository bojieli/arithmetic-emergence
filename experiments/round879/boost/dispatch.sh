set -eu
tar cf - *.bin lane.sh move.cu energy.cuh init.py worker.sh reduce.py run.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r879 && cd /public-tools/r879 && tar xkf - && ln -s ../r840/weak.npz profile.npz && sh lane.sh 0 balanced .57 0 2 balanced .57 .0003 3 balanced .57 -.0003 1 balanced .64 0 6 balanced .64 .0003 7 balanced .64 -.0003'
