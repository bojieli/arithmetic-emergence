set -eu
send(){
 host=$1;prior=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r875 && cd /public-tools/r875 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && test -r weak.npz && test -r mixed.npz && prior=$prior sh lane.sh $*"
}
send cloudml4 r872 5 return l200 .04 6 return m200 .04 7 return w200 .04 &
send cloudml2 r872 0 inverse l200 .04 1 inverse m200 .04 2 inverse w200 .04 &
wait
