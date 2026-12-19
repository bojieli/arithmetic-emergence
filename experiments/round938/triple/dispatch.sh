set -eu
send(){
 host=$1;shift
 src=r840;pure=r869;dir='mkdir /public-tools/r938'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r938 && ln -s /dev/shm/arithmetic-r938 /public-tools/r938';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r938 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r920 sh lane.sh $*"
}
send cloudml4 0 pair m200 .04
send cloudml5 3 inverse m200 .04
send cloudml2 1 pair l200 .04 2 inverse l200 .04
