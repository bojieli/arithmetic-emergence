set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r893 && cd /public-tools/r893 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz ../r863/pure.npz . && test -r pure.npz && prior=r887 sh lane.sh 0 pair l200 .02 2 pair m200 .02 3 isolated l200 .02 1 inverse l200 .02 6 inverse m200 .02 7 isolated m200 .02'
