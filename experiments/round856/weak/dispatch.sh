set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r856 && cd /public-tools/r856 && tar xkf - && ln -s ../r840/2_2.bin ../r840/mixed.npz ../r840/weak.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml4 5 positive m200 .04 6 positive w200 .04 7 positive l200 .04 &
send cloudml2 0 negative m200 .04 1 negative w200 .04 2 negative l200 .04 &
wait
