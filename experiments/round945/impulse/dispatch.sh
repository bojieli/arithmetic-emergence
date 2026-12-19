set -eu
send(){
 host=$1;shift
 src=r840;pure=r869;dir='mkdir /public-tools/r945'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r945 && ln -s /dev/shm/arithmetic-r945 /public-tools/r945';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r945 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r924 sh lane.sh $*"
}
send cloudml2 3 low l200 .04 4 low m200 .04 5 low p200 .04 6 high l200 .04 7 high m200 .04
send cloudml4 4 high p200 .04
