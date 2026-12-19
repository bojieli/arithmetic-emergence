set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh -C ../../round494/moving pure.npz |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r863 && cd /public-tools/r863 && tar xkf - && ln -s ../r840/2_2.bin . && sh lane.sh 4 pulse p200 .04 5 isolated p200 .04'
