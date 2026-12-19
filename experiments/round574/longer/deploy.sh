set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r574'
 scp -O long.py lane.sh "../../round557/local/$c/evolve.cu" "$host:/public-tools/r574/"
 mier-connect ssh "$host" -- 'cd /public-tools/r574;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 6 kick .005 7 kick -.005 &
deploy_pair cloudml5 1.02 2 rest .005 3 rest -.005 &
wait
