set -eu
tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh|mier-connect ssh cloudml4 -- 'mkdir /public-tools/r792 && cd /public-tools/r792 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh 2 tour boost 1 3 tour rest 1 4 balanced boost 1 5 balanced rest 1'
