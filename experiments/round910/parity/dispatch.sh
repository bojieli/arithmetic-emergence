set -eu
send(){
 host=$1;src=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r910 && cd /public-tools/r910 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r mixed.npz && prior=r899 sh lane.sh $*"
}
send cloudml5 r860 0 48 mw200 .04
send cloudml3 r840 4 -48 mw200 .04 5 -48 ww200 .04
send cloudml4 r840 2 48 ww200 .04
