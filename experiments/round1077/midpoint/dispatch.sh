set -eu
COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh|mier-connect ssh cloudml3 -- 'mkdir /dev/shm/arithmetic-r1077 && ln -s /dev/shm/arithmetic-r1077 /public-tools/r1077 && cd /public-tools/r1077 && tar xkf - && ln -s /public-tools/r969/mixed.npz /public-tools/r969/2_2.bin . && test -r mixed.npz && test -r 2_2.bin && prior=r1048 sh lane.sh 5 high m200 .04'
