set -eu
tar cf - init.py move.cu reduce.py worker.sh lane.sh trace.txt grad.txt run.sh |mier-connect ssh cloudml5 -- 'mkdir /public-tools/r897 && cd /public-tools/r897 && tar xkf - && ln -s ../r860/2_2.bin ../r860/mixed.npz ../r860/weak.npz . && test -r mixed.npz && prior=r884 sh lane.sh 0 replay l200 .04 1 replay m200 .04 2 replay w200 .04'
