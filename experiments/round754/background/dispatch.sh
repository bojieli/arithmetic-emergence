set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r754 && cd /public-tools/r754 && tar xkf - && ln -s ../r744/weak.npz ../r744/0_2.bin ../r744/2_2.bin . && sh lane.sh $*"
}
send cloudml3 3 tour vacuum .0003
