set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r569'
 scp -O long.py lane.sh "../../round567/neutral/$c/evolve.cu" "$host:/public-tools/r569/"
 mier-connect ssh "$host" -- 'cd /public-tools/r569;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 4 rest .005 5 rest -.005 &
deploy_pair cloudml3 0.98 0 kick .005 1 kick -.005 5 rest -.005 &
deploy_pair cloudml 1.02 2 kick .005 3 kick -.005 &
deploy_pair cloudml5 0.98 1 rest .005 &
wait
