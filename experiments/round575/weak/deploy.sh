set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r575'
 scp -O ../../round494/moving/weak.npz long.py lane.sh "../../round557/local/$c/evolve.cu" "$host:/public-tools/r575/"
 mier-connect ssh "$host" -- 'cd /public-tools/r575;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 0 kick 0 1 rest 0 &
deploy_pair cloudml2 0.98 2 kick 0 6 rest 0 &
wait
