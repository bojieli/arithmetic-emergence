set -eu
send(){
 h=$1;tag=$2;shift 2
 tar cf - move.cu reduce.py init.py lane.sh worker.sh | mier-connect ssh "$h" -- "mkdir /public-tools/r751 && cd /public-tools/r751 && tar xkf - && ln -s ../r748$tag/profile.npz ../r748$tag/0_2.bin ../r748$tag/2_2.bin . && sh lane.sh $*"
}
send cloudml mixed 2 tour rest .0003 3 tour rest -.0003 0 tour boost .0003 1 tour boost -.0003 &
send cloudml2 pure 2 tour rest .0003 3 tour rest -.0003 6 tour boost .0003 0 tour boost -.0003 &
wait
