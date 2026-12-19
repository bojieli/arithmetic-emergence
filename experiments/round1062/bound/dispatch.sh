set -eu
send(){
 host=$1;shift
 src=r840;pure=r526;dir='mkdir /public-tools/r1062'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r1062 && ln -s /dev/shm/arithmetic-r1062 /public-tools/r1062';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r1062 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r1046 sh lane.sh $*"
}
send cloudml3 1 high l200 .04
