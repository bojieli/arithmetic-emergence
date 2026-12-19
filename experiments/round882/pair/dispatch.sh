set -eu
COPYFILE_DISABLE=1 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml4 -- 'mkdir /public-tools/r882 && cd /public-tools/r882 && tar xkf - && ln -s ../r840/2_2.bin ../r869/pure.npz . && test -r pure.npz && prior=r873 sh lane.sh 2 pair p200 .04 3 inverse p200 .04'
