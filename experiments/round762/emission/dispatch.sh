set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r762 && cd /public-tools/r762 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml3 0 tour pair200 .04 1 tour pair240 .04 2 uniform pair200 .04 3 uniform pair240 .04 &
send cloudml4 0 tour pair200 .08 1 tour pair240 .08 &
wait
