set -eu
tar cf - *.bin lane.sh move.cu energy.cuh init.py worker.sh reduce.py run.sh |mier-connect ssh cloudml4 -- 'mkdir /public-tools/r854 && cd /public-tools/r854 && tar xkf - && ln -s ../r840/weak.npz profile.npz && sh lane.sh 0 balanced .48 0'
