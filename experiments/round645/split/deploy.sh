set -eu
send(){
 host=$1;family=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r645'
 scp -O run.cu lane.sh $2_1e-05.bin "$host:/public-tools/r645/"
 mier-connect ssh "$host" -- "cd /public-tools/r645 && sh lane.sh $*"
}
send cloudml2 mixed 2 mixed_mean .05 1e-05 &
send cloudml3 mixed 2 mixed_transverse .05 1e-05 &
send cloudml4 mixed 1 mixed_xonly .05 1e-05 &
send cloudml5 mixed 1 mixed_noX .05 1e-05 &
wait
