set -eu
send(){
 host=$1;p=$2;shift 2
 mier-connect ssh "$host" -- "mkdir /public-tools/r602 && cd /public-tools/r602 && ln -s ../r592/$p.npz . && test -s $p.npz"
 scp -O map.npy lane.sh long.py evolve.cu "$host:/public-tools/r602/"
 mier-connect ssh "$host" -- "cd /public-tools/r602 && sh lane.sh $*"
}
send cloudml pure 2 pure rest 0 3 pure kick 0 &
send cloudml3 mixed 0 mixed rest 0 3 mixed kick 0 &
send cloudml5 weak 0 weak rest 0 &
send cloudml2 weak 1 weak kick 0 &
wait
