set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r755 && cd /public-tools/r755 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml2 0 tour iso .04 1 tour pair200 .04 4 tour pair240 .04 6 uniform iso .04 7 uniform pair200 .04 &
send cloudml5 3 uniform pair240 .04 1 tour iso .08 &
send cloudml4 6 tour pair200 .08 7 tour pair240 .08 &
wait
