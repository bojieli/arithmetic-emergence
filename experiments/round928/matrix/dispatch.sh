set -eu
send(){
 host=$1;shift
 src=r840;pure=r869;dir='mkdir /public-tools/r928'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r928 && ln -s /dev/shm/arithmetic-r928 /public-tools/r928';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r928 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r902 sh lane.sh $*"
}
send cloudml4 5 uniform wp300 .04 6 uniform mp300 .04 7 uniform pp300 .04
send cloudml5 1 uniform wp240 .04 2 uniform mp240 .04
send cloudml2 0 uniform pp240 .04
