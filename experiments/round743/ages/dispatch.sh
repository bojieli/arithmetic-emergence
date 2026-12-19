set -eu
send(){
 h=$1;shift
 tar cf - *.bin input.py fly.cu worker.sh lane.sh | mier-connect ssh "$h" -- "mkdir /public-tools/r743 && cd /public-tools/r743 && tar xkf - && sh lane.sh $*"
}
send cloudml 0 0 1 rest 1 0 1 boost 2 0 2 rest 3 0 2 boost &
send cloudml5 1 1 1 rest 2 1 1 boost 3 1 2 rest &
send cloudml3 0 2 1 rest 1 2 1 boost 2 2 2 rest 3 2 2 boost &
send cloudml4 0 3 1 rest 1 3 1 boost 2 3 2 rest 3 3 2 boost 4 1 2 boost &
wait
