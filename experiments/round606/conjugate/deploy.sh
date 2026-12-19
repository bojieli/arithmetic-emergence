set -eu
send(){
 host=$1;p=$2;shift 2
 mier-connect ssh "$host" -- "mkdir /public-tools/r606 && cd /public-tools/r606 && ln -s ../r592/$p.npz . && test -s $p.npz"
 scp -O map.npy lane.sh long.py evolve.cu "$host:/public-tools/r606/"
 mier-connect ssh "$host" -- "cd /public-tools/r606 && sh lane.sh $*"
}
send cloudml pure 3 pure rest 0 &
send cloudml4 pure 5 pure kick 0 &
send cloudml3 mixed 2 mixed rest 0 3 mixed kick 0 &
send cloudml2 weak 1 weak rest 0 2 weak kick 0 &
wait
