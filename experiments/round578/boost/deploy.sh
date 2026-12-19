set -eu
deploy_pair(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r578'
 scp -O ../../round494/moving/mixed.npz long.py lane.sh "$c/evolve.cu" "$host:/public-tools/r578/"
 mier-connect ssh "$host" -- 'cd /public-tools/r578;sh lane.sh '"$*"';cat started/pids'
}
deploy_pair cloudml4 1.02 2 boost 0 &
deploy_pair cloudml5 0.98 0 boost 0 &
deploy_pair cloudml 0.99 0 rest 0 &
deploy_pair cloudml2 1.01 1 rest 0 &
wait
