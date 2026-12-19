set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r756 && cd /public-tools/r756 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml4 0 tour iso .08 1 tour pair200 .08 2 tour pair240 .08 3 tour iso .04 4 tour pair200 .04 5 tour pair240 .04 &
send cloudml3 0 uniform iso .04 1 uniform pair200 .04 2 uniform pair240 .04 &
wait
