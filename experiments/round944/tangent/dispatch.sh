set -eu
send(){
 host=$1;shift
 src=r840;pure=r869;dir='mkdir /public-tools/r944'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r944 && ln -s /dev/shm/arithmetic-r944 /public-tools/r944';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r944 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r928 sh lane.sh $*"
}
send cloudml4 5 80 ww200 .04 6 80 mw200 .04 7 -48 ww200 .04
send cloudml2 0 -48 mw200 .04
