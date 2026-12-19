set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r750 && cd /public-tools/r750 && tar xkf - && ln -s ../r744/weak.npz ../r744/0_2.bin ../r744/2_2.bin . && sh lane.sh $*"
}
send cloudml4 0 tour rest .0003 1 tour rest -.0003 3 tour boost .0003 5 tour boost -.0003 &
send cloudml3 2 uniform rest .0003 0 uniform rest -.0003 &
send cloudml5 3 uniform boost .0003 2 uniform boost -.0003 &
wait
