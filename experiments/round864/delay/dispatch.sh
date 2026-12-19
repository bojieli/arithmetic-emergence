set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r864 && cd /public-tools/r864 && tar xkf - && ln -s ../r840/2_2.bin ../r840/mixed.npz ../r840/weak.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml2 5 early l200 .04 6 early m200 .04 7 early w200 .04
