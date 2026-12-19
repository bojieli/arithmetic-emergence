set -eu
send(){
 h=$1;shift
 COPYFILE_DISABLE=1 tar cf - pure.npz move.cu reduce.py init.py lane.sh worker.sh run.sh |mier-connect ssh "$h" -- "mkdir /public-tools/r779 && cd /public-tools/r779 && tar xkf - && ln -s ../r753/weak.npz ../r753/0_2.bin ../r753/2_2.bin . && sh lane.sh $*"
}
send cloudml3 4 tour pw200 .04 5 tour p200 .04 6 tour pw240 .04 7 tour p240 .04 &
send cloudml5 2 tour pw200 .08 3 tour p200 .08 &
wait
