set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r766 && cd /public-tools/r766 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml3 0 tour iso .04 1 tour pair200 .04 2 tour pair240 .04 3 tour iso .08 6 tour pair200 .08 &
send cloudml4 6 tour pair240 .08 &
wait
