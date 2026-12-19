set -eu
send(){
 host=$1;shift
 src=r840;pure=r526;dir='mkdir /public-tools/r947'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r947 && ln -s /dev/shm/arithmetic-r947 /public-tools/r947';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r947 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r912 sh lane.sh $*"
}
send cloudml3 0 low l200 .04 1 low m200 .04 2 low p200 .04 3 high l200 .04 6 high m200 .04 7 high p200 .04
