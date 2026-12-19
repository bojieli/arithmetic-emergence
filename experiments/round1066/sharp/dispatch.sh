set -eu
send(){
 host=$1;shift
 src=r840;pure=r969;dir='mkdir /public-tools/r1066'
 if test "$host" = cloudml5;then src=r860;pure=r853;fi
 if test "$host" = cloudml2;then dir='mkdir /dev/shm/arithmetic-r1066 && ln -s /dev/shm/arithmetic-r1066 /public-tools/r1066';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r1066 && tar xkf - && ln -s /public-tools/$src/2_2.bin /public-tools/$src/weak.npz /public-tools/$src/mixed.npz /public-tools/$pure/pure.npz . && test -r pure.npz && prior=r1018 sh lane.sh $*"
}
send cloudml2 7 high l200 .04
