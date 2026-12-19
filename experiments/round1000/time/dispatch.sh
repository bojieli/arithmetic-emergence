set -eu
tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r1000 && cd /public-tools/r1000 && tar xkf - && ln -s ../r969/pure.npz . && test -r pure.npz && prior=r990 sh lane.sh 1 rest p200 .04 6 plus p200 .04 7 minus p200 .04'
