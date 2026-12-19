set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r632'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r632/"
 mier-connect ssh "$host" -- "cd /public-tools/r632 && sh lane.sh $*"
}
send cloudml3 mixed 0 mixed_swap .05 1e-05 &
send cloudml4 mixed 6 mixed_swap .05 0 &
wait
