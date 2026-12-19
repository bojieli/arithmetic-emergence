set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r620'
 scp -O run.cu lane.sh ${family}_*_1e-05.bin "$host:/public-tools/r620/"
 mier-connect ssh "$host" -- "cd /public-tools/r620 && sh lane.sh $*"
}
send cloudml mixed 0 mixed_uniform .1 1 mixed_swap .1 &
send cloudml2 mixed 1 mixed_uniform .05 2 mixed_swap .05 &
send cloudml5 weak 0 weak_uniform .1 2 weak_swap .1 &
send cloudml3 weak 3 weak_uniform .05 &
send cloudml4 weak 6 weak_swap .05 &
wait
