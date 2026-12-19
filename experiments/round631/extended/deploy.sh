set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r631'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r631/"
 mier-connect ssh "$host" -- "cd /public-tools/r631 && sh lane.sh $*"
}
send cloudml mixed 0 mixed_swap .05 1e-05 2 mixed_uniform .05 1e-05 &
send cloudml2 mixed 1 mixed_swap .1 1e-05 5 mixed_uniform .1 1e-05 &
send cloudml4 mixed 4 mixed_swap .05 0 5 mixed_swap .05 1e-07 &
send cloudml5 weak 2 weak_uniform .05 1e-05 3 weak_swap .05 1e-05 &
send cloudml3 weak 1 weak_swap .1 1e-05 &
wait
