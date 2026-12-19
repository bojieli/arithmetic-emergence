set -eu
deploy_size(){
 host=$1;shift
 mier-connect ssh "$host" -- 'mkdir /public-tools/r536'
 scp -O launch.sh long.py "$host:/public-tools/r536/"
 mier-connect ssh "$host" -- "cd /public-tools/r536 && bash launch.sh $* && cat started/pids"
}
deploy_size cloudml pure 0 .005 0.0025
deploy_size cloudml2 mixed 2 .005 0.0025 6 -.005 -0.0025
deploy_size cloudml3 pure 6 -.005 -0.0025
