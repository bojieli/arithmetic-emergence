set -eu
tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml5 -- 'mkdir /public-tools/r1049 && cd /public-tools/r1049 && tar xkf - && ln -s ../r969/mixed.npz . && test -r mixed.npz && prior=r1025 sh lane.sh 0 rest m200 .04 3 plus m200 .04'
tar cf - walk.npz init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml4 -- 'mkdir /public-tools/r1049 && cd /public-tools/r1049 && tar xkf - && ln -s ../r969/mixed.npz . && test -r mixed.npz && prior=r1025 sh lane.sh 2 minus m200 .04'
