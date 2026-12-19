set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r636'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r636/"
 mier-connect ssh "$host" -- "cd /public-tools/r636 && sh lane.sh $*"
}
send cloudml3 mixed 6 mixed_swap .1 1e-05 &
send cloudml4 mixed 3 mixed_swap .025 1e-05 &
wait
