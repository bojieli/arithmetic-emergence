set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r749 && cd /public-tools/r749 && tar xkf - && ln -s ../r744/weak.npz ../r744/0_2.bin ../r744/2_2.bin . && sh lane.sh $*"
}
send cloudml3 0 rest 1 .02 1 boost 1 .02 2 rest 2 .02 &
send cloudml5 1 rest 2 .01 2 boost 2 .01 3 boost 2 .02 &
wait
