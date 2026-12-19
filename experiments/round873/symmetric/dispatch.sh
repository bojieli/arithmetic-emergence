set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r873 && cd /public-tools/r873 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml4 r862 2 pair m200 .04 3 pair l200 .04
send cloudml2 r864 5 inverse l200 .04 6 inverse m200 .04 7 pair w200 .04
