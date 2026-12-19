set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r633'
 scp -O run.cu lane.sh ${family}_*.bin "$host:/public-tools/r633/"
 mier-connect ssh "$host" -- "cd /public-tools/r633 && sh lane.sh $*"
}
send cloudml3 mixed 5 mixed_swap .05 1e-05 7 mixed_swap .05 1e-07
