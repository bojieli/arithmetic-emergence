set -eu
send(){
 host=$1;shift
 src=r840;pure=r869;dir='mkdir /public-tools/r959'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r959 && ln -s /dev/shm/arithmetic-r959 /public-tools/r959';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r959 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r944 sh lane.sh $*"
}
send cloudml2 0 half mm240 .04
send cloudml4 5 half mp240 .04 6 half pp240 .04 7 half m240 .04
mier-connect ssh cloudml4 -- 'cd /public-tools/r959 && prior=r938 sh lane.sh 0 half p240 .04'
