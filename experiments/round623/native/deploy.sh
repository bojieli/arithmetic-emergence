set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r623'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r623/"
 mier-connect ssh "$host" -- "cd /public-tools/r623 && sh lane.sh $*"
}
send cloudml mixed 0 mixed .1 1e-05 1 mixed .05 1e-05 &
send cloudml5 pure 2 pure .1 1e-05 &
send cloudml3 pure 3 pure .05 1e-05 &
send cloudml2 weak 1 weak .1 1e-05 2 weak .05 1e-05 &
wait
