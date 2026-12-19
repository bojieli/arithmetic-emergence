set -eu
tar cf - *.bin init.py lane.sh run.sh worker.sh reduce.py move.cu|mier-connect ssh cloudml2 -- 'mkdir /public-tools/r849 && cd /public-tools/r849 && tar xkf - && ln -s ../r844/profile.npz . && test -r profile.npz && sh lane.sh 5 balanced .48 0 7 balanced .40 0'
