set -eu
send(){
 host=$1;prior=$2;shift 2
 src=r840; if test "$host" = cloudml5;then src=r860;fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r899 && cd /public-tools/r899 && tar xkf - && ln -s ../$src/2_2.bin ../$src/weak.npz ../$src/mixed.npz . && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml2 r896 3 1 mw200 .04 4 1 ww200 .04 7 2 mw200 .04
send cloudml4 r888 2 3 mw200 .04 3 3 ww200 .04
send cloudml3 r888 4 4 mw200 .04 5 4 ww200 .04
send cloudml5 r897 0 2 ww200 .04
