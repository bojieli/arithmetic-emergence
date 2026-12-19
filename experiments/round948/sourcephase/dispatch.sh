set -eu
send(){
 host=$1;prior=$2;shift 2
 src=r840
 if test "$host" = cloudml5;then src=r860;fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r948 && cd /public-tools/r948 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml3 r932 4 1 mm240 .04 5 1 wm240 .04
send cloudml4 r912 1 2 mm240 .04 3 2 wm240 .04
send cloudml5 r938 1 3 mm240 .04 2 3 wm240 .04
mier-connect ssh cloudml4 -- 'cd /public-tools/r948 && prior=r932 sh lane.sh 2 4 mm240 .04'
mier-connect ssh cloudml5 -- 'cd /public-tools/r948 && prior=r932 sh lane.sh 0 4 wm240 .04'
