set -eu
send(){
 host=$1;shift
 tar cf - init.py weights.txt move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r872 && cd /public-tools/r872 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz ../r869/pure.npz . && test -r pure.npz && test -r weak.npz && test -r mixed.npz && sh lane.sh $*"
}
send cloudml4 5 echo l200 .04 6 echo m200 .04 7 echo p200 .04 &
send cloudml2 0 opposite l200 .04 1 opposite m200 .04 2 opposite p200 .04 &
wait
