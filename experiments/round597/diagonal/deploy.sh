set -eu
send(){
 host=$1;p=$2;shift 2
 mier-connect ssh "$host" -- "mkdir /public-tools/r597 && cd /public-tools/r597 && ln -s ../r592/$p.npz . && test -s $p.npz"
 scp -O lane.sh long.py evolve.cu "$host:/public-tools/r597/"
 mier-connect ssh "$host" -- "cd /public-tools/r597 && sh lane.sh $*"
}
send cloudml pure 0 pure rest 0 1 pure kick 0 &
send cloudml3 mixed 1 mixed rest 0 4 mixed kick 0 &
send cloudml5 weak 2 weak rest 0 &
send cloudml2 weak 2 weak kick 0 &
wait
