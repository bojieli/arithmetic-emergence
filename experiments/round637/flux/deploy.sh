set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r637'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r637/"
 mier-connect ssh "$host" -- "cd /public-tools/r637 && sh lane.sh $*"
}
send cloudml mixed 3 mixed .025 1e-05 &
send cloudml2 pure 6 pure .025 1e-05 &
send cloudml3 weak 4 weak .025 1e-05 &
wait
