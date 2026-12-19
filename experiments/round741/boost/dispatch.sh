set -eu
send(){
 h=$1;shift
 tar cf - *.bin input.py fly.cu worker.sh lane.sh | mier-connect ssh "$h" -- "mkdir /public-tools/r741 && cd /public-tools/r741 && tar xkf - && sh lane.sh $*"
}
send cloudml4 0 0 1 rest 1 0 1 boost 2 0 2 rest 5 0 2 boost 6 2 1 rest 7 2 1 boost &
send cloudml3 6 2 2 rest &
send cloudml5 1 2 2 boost &
wait
