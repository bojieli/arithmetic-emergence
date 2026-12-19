set -eu
launch_width(){
 host=$1;shift
 mier-connect ssh "$host" -- 'mkdir /public-tools/r555'
 scp -O long.py launch.sh "$host:/public-tools/r555/"
 mier-connect ssh "$host" -- "cd /public-tools/r555;sh launch.sh $*;cat started/pids"
}
launch_width cloudml4 pure 2 .005 strong 6 -.005 strong
launch_width cloudml pure 0 .005 rest
launch_width cloudml3 pure 6 -.005 rest
launch_width cloudml2 mixed 2 .005 strong 6 -.005 strong
launch_width cloudml5 mixed 0 .005 rest
