set -eu
send(){
 host=$1;prior=$2;shift 2
 src=r840
 if test "$host" = cloudml5;then src=r860;fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r902 && cd /public-tools/r902 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml4 r892 5 uniform mw300 .04 6 uniform ww300 .04 7 uniform mw240 .04
send cloudml5 r897 1 uniform ww240 .04 2 uniform mw200 .04
send cloudml2 r892 0 uniform ww200 .04
