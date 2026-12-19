set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh trace.txt |mier-connect ssh cloudml2 -- 'mkdir /public-tools/r883 && cd /public-tools/r883 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=r873 sh lane.sh 5 replay l200 .04 6 replay m200 .04 7 replay w200 .04'
