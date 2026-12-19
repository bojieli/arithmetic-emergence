set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r595'
 files=''
 for p in $profiles;do files="$files ../../round594/static/$p.npz";done
 scp -O lane.sh long.py evolve.cu $files "$host:/public-tools/r595/"
 mier-connect ssh "$host" -- "cd /public-tools/r595 && sh lane.sh $*"
}
send cloudml2 weak 1 weak kick 0 &
send cloudml4 pure 2 pure kick 0 &
send cloudml5 mixed 0 mixed kick 0 &
wait
