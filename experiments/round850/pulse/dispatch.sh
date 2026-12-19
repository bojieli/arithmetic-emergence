set -eu
send(){
 host=$1;shift
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "cd /public-tools/r850 && tar xkf - && ln -s ../r840/2_2.bin ../r840/mixed.npz ../r840/weak.npz . && test -r mixed.npz && test -r weak.npz && sh lane.sh $*"
}
send cloudml3 3 pulse l200 .04 4 pulse m200 .04 5 pulse w200 .04
