set -eu
tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r997 && cd /public-tools/r997 && tar xkf - && ln -s ../r969/pure.npz . && test -r pure.npz && prior=r969 sh lane.sh 4 plus p200 .04 5 minus p200 .04'
