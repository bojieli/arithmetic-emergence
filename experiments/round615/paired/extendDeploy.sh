set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r618'
 files=''
 for p in $profiles;do files="$files ../../round609/commuting/$p.npz";done
 scp -O extend.sh extendLane.sh long.py evolve.cu $files "$host:/public-tools/r618/"
 mier-connect ssh "$host" -- "cd /public-tools/r618 && sh extendLane.sh $*"
}
send cloudml3 weak_uniform 7 weak_uniform rest
