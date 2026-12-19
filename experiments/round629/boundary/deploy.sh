set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r629'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r629/"
 mier-connect ssh "$host" -- "cd /public-tools/r629 && sh lane.sh $*"
}
send cloudml mixed 1 mixed .05 1e-05 &
send cloudml2 pure 2 pure .05 1e-05 &
send cloudml3 weak 3 weak .05 1e-05 &
send cloudml4 pure 6 pure .1 1e-05 7 pure .05 0 &
send cloudml5 mixed 0 mixed .05 0 &
wait
