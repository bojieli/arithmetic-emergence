set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r865 && cd /public-tools/r865 && tar xkf - && ln -s ../r840/2_2.bin ../r840/mixed.npz ../r840/weak.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml4 4 reverse m200 .04 &
send cloudml2 4 reverse l200 .04 &
wait
