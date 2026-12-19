set -eu
launch_speed(){
 host=$1;c=$2;shift 2
 mier-connect ssh "$host" -- "mkdir -p /public-tools/r557 && mkdir /public-tools/r557/$c"
 scp -O long.py lane.sh "$c/evolve.cu" "$host:/public-tools/r557/$c/"
 mier-connect ssh "$host" -- "cd /public-tools/r557/$c;sh lane.sh $c $*;cat pids"
}
launch_speed cloudml4 1.02 3 rest 7 kick
launch_speed cloudml4 0.98 1 rest
launch_speed cloudml5 0.98 1 kick
