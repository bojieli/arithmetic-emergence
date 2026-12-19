set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh -C ../../round494/moving weak.npz mixed.npz|mier-connect ssh cloudml3 -- 'mkdir /public-tools/r811 && cd /public-tools/r811 && tar xkf - && ln -s ../r753/2_2.bin . && sh lane.sh 0 uniform mw240 .04 2 uniform ww240 .04'
