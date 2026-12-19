set -eu
h=$1;shift
tar cf - fly.cu lane.sh worker.sh lane?.txt *.bin |mier-connect ssh "$h" -- "mkdir /public-tools/r736 && cd /public-tools/r736 && tar xkf - && sh lane.sh $*"
