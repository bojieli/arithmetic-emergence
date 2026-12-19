set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r619'
 files=''
 for p in $profiles;do files="$files ../../round494/moving/$p.npz";done
 scp -O map.npy lane.sh long.py evolve.cu $files "$host:/public-tools/r619/"
 mier-connect ssh "$host" -- "cd /public-tools/r619 && sh lane.sh $*"
}
send cloudml4 mixed 6 mixed rest 0 7 mixed kick 0 &
send cloudml5 pure 2 pure rest 0 3 pure kick 0 &
wait
