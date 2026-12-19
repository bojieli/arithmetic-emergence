set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r611'
 files=''
 for p in $profiles;do files="$files ../../round609/commuting/$p.npz";done
 scp -O lane.sh long.py evolve.cu $files "$host:/public-tools/r611/"
 mier-connect ssh "$host" -- "cd /public-tools/r611 && sh lane.sh $*"
}
send cloudml "pure_uniform pure_solo" 0 pure_uniform 1 pure_solo &
send cloudml2 "weak_uniform weak_solo" 1 weak_uniform 2 weak_solo &
send cloudml3 "mixed_uniform mixed_solo" 1 mixed_uniform 3 mixed_solo &
wait
