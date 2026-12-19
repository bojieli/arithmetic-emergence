set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r592'
 files=''
 for p in $profiles;do files="$files ../../round494/moving/$p.npz";done
 scp -O lane.sh long.py evolve.cu $files "$host:/public-tools/r592/"
 mier-connect ssh "$host" -- "cd /public-tools/r592 && sh lane.sh $*"
}
send cloudml3 mixed 1 mixed rest 0 4 mixed rest 1 5 mixed kick 0 7 mixed kick 1 &
send cloudml pure 0 pure rest 0 1 pure rest 1 3 pure kick 0 &
send cloudml4 pure 0 pure kick 1 &
send cloudml5 weak 1 weak rest 0 2 weak rest 1 3 weak kick 0 &
send cloudml2 weak 2 weak kick 1 &
wait
