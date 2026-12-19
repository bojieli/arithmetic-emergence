set -eu
send(){
 host=$1;src=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r836 && cd /public-tools/r836 && tar xkf - && ln -s ../r753/2_2.bin . && ln -s ../$src/weak.npz ../$src/mixed.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml3 r811 1 uniform mw300 .04 6 uniform ww300 .04 7 uniform m300 .04 &
send cloudml2 r764 5 uniform l300 .04 &
wait
