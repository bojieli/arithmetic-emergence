set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r565'
 scp -O long.py lane.sh "../../round557/local/$c/evolve.cu" "$host:/public-tools/r565/"
 mier-connect ssh "$host" -- 'cd /public-tools/r565;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 4 rest .005 5 rest -.005 6 kick .005 7 kick -.005
deploy_pair cloudml5 0.98 1 rest .005 2 kick .005 3 kick -.005
