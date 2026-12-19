set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r763 && cd /public-tools/r763 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml 0 tour pair200 .08 .25 1 tour pair240 .08 .25 2 tour pair200 .08 .5 3 tour pair240 .08 .5 &
send cloudml4 2 tour pair200 .08 1.25 3 tour pair240 .08 1.25 6 uniform pair200 .04 .25 7 uniform pair200 .04 .5 &
send cloudml3 6 uniform pair200 .04 1.25 &
wait
