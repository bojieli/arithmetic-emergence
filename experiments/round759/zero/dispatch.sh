set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r759 && cd /public-tools/r759 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml2 5 tour iso .04 6 tour pair200 .04 7 tour pair240 .04 &
send cloudml3 3 tour iso .08 6 tour pair200 .08 &
send cloudml4 6 tour pair240 .08 &
wait
