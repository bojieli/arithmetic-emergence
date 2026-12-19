set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r775 && cd /public-tools/r775 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml4 0 tour iso .04 1 tour pair200 .04 2 tour pair220 .04 3 tour pair240 .04 4 tour pair260 .04 5 tour pair280 .04 6 tour pair300 .04 7 tour pair320 .04
