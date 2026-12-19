set -eu
send(){
 host=$1;p=$2;shift 2;prev=r592;case "$host" in cloudml2) prev=r526;;cloudml5) prev=r528;;esac
 mier-connect ssh "$host" -- "mkdir /public-tools/r610 && cd /public-tools/r610 && ln -s ../$prev/$p.npz . && test -s $p.npz"
 scp -O map.npy lane.sh long.py evolve.cu "$host:/public-tools/r610/"
 mier-connect ssh "$host" -- "cd /public-tools/r610 && sh lane.sh $*"
}
send cloudml4 pure 1 pure kick .005 2 pure kick -.005 4 pure rest .005 5 pure rest -.005 &
send cloudml3 mixed 2 mixed kick .005 &
send cloudml5 mixed 1 mixed kick -.005 &
send cloudml2 mixed 6 mixed rest .005 &
wait
