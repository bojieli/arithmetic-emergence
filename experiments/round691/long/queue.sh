set -eu
send_long_runs(){
 h=$1;shift
 tar cf - lane.sh cube.cu *.bin|mier-connect ssh "$h" -- "mkdir /public-tools/r691 && cd /public-tools/r691 && tar xkf - && sh lane.sh $*"
}
send_long_runs cloudml3 2 top random66513 6 low random66514 &
send_long_runs cloudml4 1 high random66501 2 bottom random66507 &
wait
