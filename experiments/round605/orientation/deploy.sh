set -eu
send(){
 host=$1;p=$2;shift 2;prev=r592;case "$host" in cloudml2) prev=r526;;esac
 mier-connect ssh "$host" -- "mkdir /public-tools/r605 && cd /public-tools/r605 && ln -s ../$prev/$p.npz . && test -s $p.npz"
 scp -O map1.npy map2.npy lane.sh long.py evolve.cu "$host:/public-tools/r605/"
 mier-connect ssh "$host" -- "cd /public-tools/r605 && sh lane.sh $*"
}
send cloudml pure 0 pure rest 1 1 pure kick 1 2 pure rest 2 &
send cloudml3 mixed 0 mixed rest 1 1 mixed kick 1 4 mixed rest 2 &
send cloudml5 weak 0 weak rest 2 2 weak kick 2 &
send cloudml4 pure 1 pure kick 2 &
send cloudml2 mixed 6 mixed kick 2 &
wait
