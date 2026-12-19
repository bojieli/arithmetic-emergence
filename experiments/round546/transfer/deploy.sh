set -eu
deploy_size(){
 host=$1;shift
 mier-connect ssh "$host" -- 'mkdir /public-tools/r546'
 scp -O start.sh long.py "$host:/public-tools/r546/"
 mier-connect ssh "$host" -- "cd /public-tools/r546 && bash start.sh $* && cat started/pids"
}
deploy_size cloudml pure 0 strong .005 2 medium .005 3 medium -.005
deploy_size cloudml2 mixed 2 strong .005 6 strong -.005
deploy_size cloudml3 pure 6 strong -.005
