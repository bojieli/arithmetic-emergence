set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r635'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r635/"
 mier-connect ssh "$host" -- "cd /public-tools/r635 && sh lane.sh $*"
}
send cloudml mixed 3 mixed .05 1e-05 &
send cloudml2 pure 6 pure .05 1e-05 &
send cloudml3 weak 4 weak .05 1e-05 &
wait
