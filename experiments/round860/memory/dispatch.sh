set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh -C ../../round741/boost 2_2.bin |mier-connect ssh cloudml5 -- 'mkdir /public-tools/r860 && cd /public-tools/r860 && tar xkf - && ln -s ../r764/weak.npz ../r853/mixed.npz . && test -r weak.npz && test -r mixed.npz && sh lane.sh 0 pulse m200 .04 1 pulse l200 .04 2 isolated m200 .04 3 isolated l200 .04'
