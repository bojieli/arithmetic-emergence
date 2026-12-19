set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r630'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r630/"
 mier-connect ssh "$host" -- "cd /public-tools/r630 && sh lane.sh $*"
}
send cloudml mixed 3 mixed .05 1e-05 &
send cloudml2 pure 6 pure .05 1e-05 &
send cloudml3 weak 4 weak .05 1e-05 5 weak .1 1e-05 6 weak .025 1e-05 &
send cloudml4 pure 0 pure .1 1e-05 3 pure .025 1e-05 &
wait
