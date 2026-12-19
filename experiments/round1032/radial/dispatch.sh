set -eu
COPYFILE_DISABLE=1 tar chf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml4 -- 'mkdir /public-tools/r1032 && cd /public-tools/r1032 && tar xkf - && ln -s ../r969/pure.npz . && test -r pure.npz && prior=r1006 sh lane.sh 4 rest p200 .04 && prior=r998 sh lane.sh 3 plus p200 .04 0 minus p200 .04'
