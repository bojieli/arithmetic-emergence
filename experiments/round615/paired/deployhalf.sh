set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir -p /public-tools/r615'
 files=''
 for p in $profiles;do files="$files ../../round609/commuting/$p.npz";done
 scp -O queue.sh refine.sh half.sh long.py evolve.cu $files "$host:/public-tools/r615/"
 mier-connect ssh "$host" -- "cd /public-tools/r615 && sh half.sh $*"
}
send cloudml4 mixed_uniform 6 mixed_uniform rest 7 mixed_uniform kick &
send cloudml5 pure_uniform 2 pure_uniform rest 3 pure_uniform kick &
wait
