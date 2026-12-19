set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r588'
 scp -O ../../round494/moving/pure.npz long.py lane.sh "../../round580/common/$c/evolve.cu" "$host:/public-tools/r588/"
 mier-connect ssh "$host" -- 'cd /public-tools/r588;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml3 0.98 2 kick 0 3 rest 0 &
deploy_pair cloudml4 1.02 4 kick 0 5 rest 0 &
wait
