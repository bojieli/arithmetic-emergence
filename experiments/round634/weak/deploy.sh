set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r634'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r634/"
 mier-connect ssh "$host" -- "cd /public-tools/r634 && sh lane.sh $*"
}
send cloudml weak 1 weak .05 1e-05 &
send cloudml2 weak 2 weak .1 1e-05 &
send cloudml3 weak 3 weak .025 1e-05 &
send cloudml4 weak 0 weak .05 0 7 weak .05 1e-07 &
send cloudml5 mixed 0 mixed .025 1e-05 &
wait
