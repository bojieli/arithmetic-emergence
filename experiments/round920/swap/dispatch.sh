set -eu
send(){
 host=$1;prior=$2;shift 2
 src=r840
 if test "$host" = cloudml5;then src=r860;fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r920 && cd /public-tools/r920 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml2 r903 1 uniform mm240 .04 2 uniform wm240 .04
send cloudml4 r903 0 uniform mm300 .04
send cloudml5 r903 3 uniform wm300 .04
