set -eu
tar cf - *.bin init.py lane.sh run.sh worker.sh reduce.py move.cu|mier-connect ssh cloudml2 -- 'mkdir /public-tools/r857 && cd /public-tools/r857 && tar xkf - && ln -s ../r844/profile.npz . && test -r profile.npz && sh lane.sh 7 balanced .48 .00015 4 balanced .48 -.00015'
