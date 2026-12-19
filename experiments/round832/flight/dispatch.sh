set -eu
tar cf - tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh|mier-connect ssh cloudml2 -- 'mkdir /public-tools/r832 && cd /public-tools/r832 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh 3 balanced .32 0'
