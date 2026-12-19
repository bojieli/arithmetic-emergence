set -eu
COPYFILE_DISABLE=1 tar cf - check? | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1091 && mkdir fine && cd fine && tar xkf - && ln -s ../final/evolve ../inputs.bin ../worker.sh . && for k in 0 1 2 3;do ln -s check$k plan$k; done; sh worker.sh'
