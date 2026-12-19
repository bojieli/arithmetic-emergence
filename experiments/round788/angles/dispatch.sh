set -eu
tar cf - xy.bin rotor.bin init.py move.cu lane.sh run.sh worker.sh|mier-connect ssh cloudml2 -- 'mkdir /public-tools/r788 && cd /public-tools/r788 && tar xkf - && ln -s ../r753/weak.npz . && sh lane.sh 5 xy .04 1 6 rotor .04 1 0 xy .04 2 1 rotor .04 2 2 xy .02 2 3 rotor .02 2 4 xy .02 1 7 rotor .02 1'
