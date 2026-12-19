set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r624'
 scp -O run.cu lane.sh ${family}_*_1e-05.bin "$host:/public-tools/r624/"
 mier-connect ssh "$host" -- "cd /public-tools/r624 && sh lane.sh $*"
}
send cloudml mixed 2 mixed_uniform .05 &
send cloudml4 mixed 6 mixed_uniform .1 7 mixed_swap .1 &
send cloudml3 mixed 7 mixed_swap .05 &
wait
