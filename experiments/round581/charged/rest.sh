set -eu
launch(){
 host=$1;c=$2;gpu=$3;folder=$4;prev=$5
 sed "s@/public-tools/r581@/public-tools/$folder@" lane.sh >"$c/lane.sh"
 mier-connect ssh "$host" -- "mkdir /public-tools/$folder && cd /public-tools/$folder && ln -s ../$prev/mixed.npz . && test -s mixed.npz"
 scp -O long.py "$c/lane.sh" "$c/evolve.cu" "$host:/public-tools/$folder/"
 mier-connect ssh "$host" -- "cd /public-tools/$folder && sh lane.sh $gpu $6 0 && cat started/pids"
}
launch cloudml3 0.99 0 r581 r518 rest &
launch cloudml 1.01 2 r581 r565 rest &
wait
