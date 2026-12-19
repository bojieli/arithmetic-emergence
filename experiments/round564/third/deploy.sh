set -eu
send_width(){
 host=$1;shift
 mier-connect ssh "$host" -- 'mkdir /public-tools/r564'
 scp -O evolve.cu launch.sh long.py "$host:/public-tools/r564/"
 mier-connect ssh "$host" -- "cd /public-tools/r564;sh launch.sh $*;cat started/pids"
}
send_width cloudml4 pure 0 .005 strong 1 -.005 strong 2 .005 rest 3 -.005 rest
send_width cloudml2 mixed 2 .005 strong 6 -.005 strong
send_width cloudml5 mixed 0 .005 rest
