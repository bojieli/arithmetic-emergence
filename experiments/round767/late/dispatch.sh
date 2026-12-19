set -eu
send(){
 h=$1;shift
 tar cf - move.cu reduce.py init.py lane.sh worker.sh run.sh|mier-connect ssh "$h" -- "mkdir /public-tools/r767 && cd /public-tools/r767 && tar xkf - && ln -s ../r764/weak.npz ../r764/mixed.npz ../r764/0_2.bin ../r764/2_2.bin . && sh lane.sh $*"
}
send cloudml2 0 tour mw200 .04 1 tour mw240 .04 2 tour m200 .04 3 tour m240 .04 4 tour w200 .04 5 tour w240 .04 6 tour mw200 .08 7 tour mw240 .08 &
send cloudml5 2 tour m200 .08 3 tour m240 .08 &
send cloudml4 7 tour w200 .08 6 tour w240 .08 &
wait
