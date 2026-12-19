set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r580'
 scp -O long.py lane.sh "$c/evolve.cu" "$host:/public-tools/r580/"
 mier-connect ssh "$host" -- 'cd /public-tools/r580;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 4 rest 0 5 kick 0 &
deploy_pair cloudml3 0.98 5 kick 0 &
deploy_pair cloudml5 0.98 1 rest 0 &
wait
