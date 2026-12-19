set -eu
send(){
 host=$1;shift
 tar cf - 0_?.bin ?_rest.bin ?_??_boost.bin input.py fly.cu worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r746 && cd /public-tools/r746 && tar xkf - && sh lane.sh $*"
}
send cloudml4 0 0 1 32_boost 1 0 2 32_boost 2 0 1 58_boost 3 0 2 58_boost 4 0 1 rest_fine 5 0 2 rest_fine &
send cloudml3 0 0 1 32_boost_fine 1 0 2 32_boost_fine 2 0 1 58_boost_fine 3 0 2 58_boost_fine &
wait
