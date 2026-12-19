set -eu
tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r1046 && cd /public-tools/r1046 && tar xkf - && ln -s ../r969/mixed.npz . && test -r mixed.npz && prior=r1021 sh lane.sh 1 rest m200 .04 6 plus m200 .04 7 minus m200 .04'
