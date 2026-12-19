set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r848 && cd /public-tools/r848 && tar xkf - && ln -s ../r840/2_2.bin ../r840/mixed.npz ../r840/weak.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml4 5 fast m200 .04 6 fast w200 .04 7 fast l200 .04 &
send cloudml2 0 slow m200 .04 1 slow w200 .04 2 slow l200 .04 &
wait
