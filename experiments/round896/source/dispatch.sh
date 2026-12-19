set -eu
tar cf - init.py move.cu reduce.py worker.sh lane.sh trace.txt run.sh |mier-connect ssh cloudml2 -- 'mkdir /public-tools/r896 && cd /public-tools/r896 && tar xkf - && ln -s ../r840/2_2.bin ../r869/pure.npz . && test -r pure.npz && prior=r887 sh lane.sh 3 replay p200 .04 && prior=r891 sh lane.sh 4 flip p200 .04 7 flip w200 .04'
