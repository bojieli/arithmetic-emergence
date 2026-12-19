set -eu
tar cf - tour.bin xy.bin uniform.bin move.cu init.py run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r790 && cd /public-tools/r790 && tar xkf - && ln -s ../r753/weak.npz . && sh lane.sh 0 tour pair200 .04 2 xy pair200 .04 3 uniform pair200 .04'
