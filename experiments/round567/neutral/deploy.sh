set -eu
launch_speed(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- "mkdir -p /public-tools/r567 && mkdir /public-tools/r567/$c"
 scp -O long.py lane.sh "$c/evolve.cu" "$host:/public-tools/r567/$c/"
 mier-connect ssh "$host" -- "cd /public-tools/r567/$c;sh lane.sh $c $*;cat pids"
}
launch_speed cloudml4 1.02 2 rest 3 kick
launch_speed cloudml5 0.98 0 rest
launch_speed cloudml3 0.98 6 kick
