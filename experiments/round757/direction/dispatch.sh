set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r757 && cd /public-tools/r757 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml5 1 tour iso .08 1 2 tour pair200 .08 1 3 tour pair240 .08 1 &
send cloudml4 6 tour iso .08 -1 7 tour pair200 .08 -1 &
send cloudml3 6 tour pair240 .08 -1 &
wait
