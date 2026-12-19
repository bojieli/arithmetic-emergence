set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r626'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r626/"
 mier-connect ssh "$host" -- "cd /public-tools/r626 && sh lane.sh $*"
}
send cloudml mixed 0 mixed .05 0 &
send cloudml2 mixed 1 mixed .05 1e-07 &
send cloudml5 pure 2 pure .05 0 3 pure .05 1e-07 &
send cloudml3 weak 1 weak .05 0 &
wait
