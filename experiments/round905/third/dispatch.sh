set -eu
tar cf - move.cu init.py worker.sh lane.sh reduce.py run.sh |mier-connect ssh cloudml2 -- 'mkdir /public-tools/r905 && cd /public-tools/r905 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r869/pure.npz . && test -r pure.npz && prior=r899 sh lane.sh 3 24 pw200 .04 4 48 pw200 .04 7 80 pw200 .04'
