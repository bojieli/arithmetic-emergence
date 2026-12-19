set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r615'
 files=''
 for p in $profiles;do files="$files ../../round609/commuting/$p.npz";done
 scp -O queue.sh lane.sh long.py evolve.cu $files "$host:/public-tools/r615/"
 mier-connect ssh "$host" -- "cd /public-tools/r615 && sh lane.sh $*"
}
send cloudml pure_uniform 0 pure_uniform rest 1 pure_uniform kick &
send cloudml2 weak_uniform 1 weak_uniform rest 2 weak_uniform kick &
send cloudml3 mixed_uniform 1 mixed_uniform rest 3 mixed_uniform kick &
wait
