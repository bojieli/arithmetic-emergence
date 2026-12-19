set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r598'
 files=''
 for p in $profiles;do files="$files ../../round594/static/$p.npz";done
 scp -O lane.sh long.py evolve.cu $files "$host:/public-tools/r598/"
 mier-connect ssh "$host" -- "cd /public-tools/r598 && sh lane.sh $*"
}
send cloudml3 mixed 5 mixed kick .005 6 mixed kick -.005 7 mixed rest .005 &
send cloudml4 pure 0 pure kick .005 3 pure kick -.005 6 pure rest .005 7 pure rest -.005 &
send cloudml5 mixed 3 mixed rest -.005 &
wait
