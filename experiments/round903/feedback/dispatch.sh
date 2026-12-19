set -eu
send(){
 host=$1;src=$2;prior=$3;shift 3
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r903 && cd /public-tools/r903 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml2 r840 r892 1 48 mw200 .04 2 48 ww200 .04
send cloudml5 r860 r898 3 80 ww200 .04
send cloudml4 r840 r898 0 80 mw200 .04
